# OpenAPI 契约

两份文档定位不同，不要混用：

| 文件 | 视角 | 说明 |
|---|---|---|
| `openapi.yaml` | 上游网关协议 | 3 个 `/xyj-api/external/*` 端点、请求签名、信封；`servers.url` 是占位，真实 host 由部署给出 |
| `service.yaml` | 能力服务 | 调用方视角，Bearer Token；**上游失败仍 HTTP 200，按 `success` 判定** |

规则：

- `openapi.yaml` 是**唯一手工真源**：HTTP 契约写在标准字段里，SDK 专用规则写在 `x-sdk-schema`、`x-sdk-errors`、`x-capabilities`、`x-protocol` 扩展里；
- 错误响应模型：业务失败仍是 HTTP 200 的 `Envelope`（`success=false`），HTTP 非 2xx / 协议或传输失败使用 `ErrorEnvelope`（`category`/`retryable`/`exitCode`）；
- 质量门禁：`npx @stoplight/spectral-cli@6 lint openapi/openapi.yaml --ruleset .spectral.yaml` + `node tools/check_openapi_coverage.mjs`（每个 operation 同时建模 2xx 与错误响应、`$ref` 可解析、`ErrorEnvelope`/`x-protocol` 完整）；
- `contract/sdk.json` 与 `contract/capabilities.json` 由 `bash tools/gen_sdk_contract.sh` 从 `openapi.yaml` 生成，不要手改；CI 用 `--check` 拦截漂移；
- `service.yaml` 是能力注册表在调用方视角的 HTTP 投影，`contract/verify.py` 结构化校验路径、方法与必填参数；
- Apifox / Redoc / Prism 直接读 OpenAPI，但不要从 GUI 反向导出覆盖源文件；
- 修改契约后依次运行 `bash tools/gen_sdk_contract.sh`、`python tools/gen_code.py`、`python contract/verify.py all`，CI 同款门禁。
