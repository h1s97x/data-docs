# xyj-api 能力服务

把「**协议 SDK**」包装成「**只需一个调用方 Token 的 HTTP 能力**」。调用方无需接触
`XYJ_PRIVATE_KEY` 等网关凭据，凭据只在本服务进程内解析；企业侧系统 / AI 客户端统一走本服务。

设计对齐 `h1s97x/whccb/altdatahub` 与 `elecredit` 的 `service/` 层：能力注册表驱动路由、
Token 哈希注册表、scope / IP 白名单 / 限流 / 缓存、失败结构化降级、有界结果投影。

## 启动

```bash
# 方式一：本地进程（默认 127.0.0.1:8804）
python -m service

# 方式二：Docker（只绑回环）
docker compose -f service/compose.yml --env-file .env up -d --build

# 生产：不发布端口，加入调用方网络；tokens.json 只读挂载
docker compose -f service/compose.internal.yml --env-file .env up -d --build
```

> 安全守卫：未配置 Token 且监听非回环地址时直接 `SystemExit(2)`；`SERVICE_ALLOWED_CIDRS`
> 解析失败时 fail closed（拒绝全部来源）。

## 配置

| 变量 | 说明 |
|---|---|
| `SERVICE_HOST` / `SERVICE_PORT` | 监听地址，默认 `127.0.0.1:8804` |
| `SERVICE_AUTH_TOKEN` | 简易单 Token（legacy 模式，仅调试） |
| `SERVICE_TOKENS_FILE` | Token 注册表路径，默认 `service/tokens.json`（存在即启用 registry 模式） |
| `SERVICE_ALLOWED_CIDRS` | 来源 IP 白名单（逗号分隔 CIDR） |
| `SERVICE_RATE_LIMIT_PER_MIN` | 每 caller+能力 的每分钟限流，默认 120 |
| `SERVICE_CACHE_TTL` | 只读能力成功结果缓存秒数，默认 600（`report_apply` 有副作用不缓存） |
| `XYJ_BASE_URL` / `XYJ_ORG_CODE` / `XYJ_ORG_NAME` / `XYJ_PRIVATE_KEY` | 网关凭据（仅服务端） |
| `XYJ_PUBLIC_KEY` | 可选：开启响应验签（只覆盖 `data`） |

Token 管理：

```bash
python -m service.issue_token issue --caller app-a --scopes upstream,report_apply --days 30
python -m service.issue_token list
python -m service.issue_token revoke <sha256 前缀>
```

注册表只存 SHA-256 哈希，`chmod 600`，原地覆盖写入以适配 bind mount。

## 端点

| 方法 | 路径 | 说明 | scope | 网关凭据 |
|---|---|---|---|---|
| GET | `/v1/ping` | 健康检查（不鉴权，不代表凭据可用） | — | 否 |
| GET | `/ui` | 极简调试台（不鉴权） | — | 否 |
| GET | `/v1/capabilities` | 能力清单 | `capabilities` | 否 |
| POST | `/v1/query/upstream` | 企业上下游查询 | `upstream` | 是 |
| POST | `/v1/query/report-apply` | 申请报告 | `report_apply` | 是 |
| POST | `/v1/query/report-query` | 查询报告 | `report_query` | 是 |
| GET | `/v1/usage` | 脱敏用量视图 | `usage` | 否 |
| GET | `/v1/metrics` | Prometheus 文本指标 | `metrics` | 否 |

请求体为平铺 JSON，例如：

```bash
curl -X POST http://127.0.0.1:8804/v1/query/upstream \
  -H 'Authorization: Bearer [TOKEN]' -H 'Content-Type: application/json' \
  -d '{"company_name":"某企业","nsrsbh":"9133...","data_key":"220_xxx"}'
```

## 本地治理与平台接入点

- Token 注册表可配置 `quota.perMinute` / `perDay` / `monthlyCap` / `allowedCapabilities`：
  ```bash
  python -m service.issue_token issue --caller backend --scopes upstream \
    --per-minute 60 --per-day 5000 --monthly-cap 100000 \
    --allowed-capabilities upstream
  ```
- 限流按 `caller + capability` 计算，429 带 `Retry-After`；日/月配额超限也走 429，
  但 `retryable=false`。
- `GET /v1/usage` 与 `GET /v1/metrics` 只含 caller / capability / 计数，不含企业名、税号或凭据。
- 重试 / 用量 / 指标委托固定 vendor 的 toolkit（`vendor/toolkit-data-sdk`，`data_sdk_kit`），
  策略从同步的 `contract/governance.json`（project=`xyj-api`）读取：有界重试默认关闭，只重试传输失败
  与上游 5xx，指数退避 + 抖动并遵守 `Retry-After`；签名、验签、参数、鉴权、限流与额度类错误不重试。
  `report_apply` 上游无幂等键，固定 1 次尝试，不受 `SERVICE_RETRY_MAX_ATTEMPTS` 影响，且不写入结果缓存。
- 按能力熔断，打开后返回 `degrade_reason=上游熔断中`，冷却后自动恢复。
- 用量按 `caller / capability / product_code` 分桶（本服务传 `product_code=capability`，现有行不变）；
  指标保持既有格式：`MetricsRenderer("xyj", include_product_code=False, breaker_label="capability")`。
- 平台接入点 `SERVICE_AUTH_BACKEND` / `SERVICE_QUOTA_BACKEND` /
  `SERVICE_METRICS_BACKEND` 当前只实现 `local` / `stdout`。

治理日志只记 `request_id` / `caller` / `capability` / `duration_ms` / `outcome` /
`degrade_reason`；不记 Token、企业名、税号或私钥。

## 响应语义（重要）

- **上游业务失败仍返回 HTTP 200**，必须通过 body 的 `success` 判定，不能只看状态码；
- 失败信封含 `category` / `retryable` / `exitCode` / `degrade_reason` / `hint` / `msg`
  （`exitCode` 按 toolkit 治理映射：`validation`/`configuration`/`contract`=2、`auth`=3、
  `upstream`/`transport`=4；SDK 的 `UpstreamError` 遗留 5 保持兼容）：
  - `configuration`：服务端未配 `XYJ_*`，不重试；
  - `validation`：参数问题，不重试；
  - `upstream`：网络/网关问题，按 `retryable` 决定是否退避重试；
  - `contract`：信封解析或验签失败，不重试；
- `data: []` / `upstreamTotal=0` 是**正常空结果**，不是服务故障，不得伪造数据；
- 大结果经有界投影（始终合法 JSON），被压缩时带 `_compacted: true`。

`ping` 只证明服务进程存活，**不证明**网关凭据可用；真正可用性以具体能力的 `success` 为准。

## 能力边界

- 轮询、落库、排序取前 N、扫码授权页留在调用方；
- 一个服务实例对应一套 `XYJ_*` 凭据；上下游与报告若为两套网关/私钥，请部署两个实例；
- 路由 / MCP tool / Skill command 的唯一真源是 `../contract/capabilities.json`。

## 测试

```bash
cd /workspace && python -m unittest discover -s service/tests -v
```
