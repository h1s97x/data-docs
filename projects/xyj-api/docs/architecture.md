# 架构：契约驱动 + 代码生成

## 分层

```
openapi/openapi.yaml        ← 唯一手工真源（HTTP 契约 + x- SDK 元数据 + 能力注册表）
        │
        ├─ tools/gen_sdk_contract.sh → contract/sdk.json（生成物，调用 .mjs）
        │                                   │
        │                                   └─ tools/gen_code.py → 11 份产物 + manifest
        ├─ tools/gen_sdk_contract.sh → contract/capabilities.json（生成物，调用 .mjs）
        ├─ contract/vectors.json      ← 跨语言行为向量（签名 / 验签 / 信封）
        └─ Redoc / Prism / Spectral   ← 直接消费 OpenAPI
        │
        ▼
sdks/[lang]/                8 种语言 SDK（生成模型/端点/错误表 + 手写协议逻辑）
service/ mcp/ skills/       能力服务 / AI 接入 / Agent Skill
```

## 为什么这样设计

OpenAPI 是业内标准，Redoc / Prism / Spectral / Apifox 都直接支持；把 SDK 专用规则放进 `x-` 扩展后，它就能同时承担「对外契约」和「生成器输入」两个角色，不再有 `sdk.json` 与 OpenAPI 双份手写真源。

- 端点路径、模型字段、错误分类在 8 种语言里各写一份必然漂移；
- 改 OpenAPI → 重跑 `gen_sdk_contract.sh` → `gen_code.py` → 所有语言同步；
- CI 的 `gen_sdk_contract.sh --check` 与 `gen_code.py --check` 把「生成物与契约不一致」变成硬门禁，手改生成物必红；
- `contract/vectors.json` 继续独立存在，用来约束手写协议层行为，OpenAPI 里用 `x-vector-group` 引用。

## 契约内容（OpenAPI `x-` 扩展 → `contract/sdk.json`）

| 段 | 内容 | 生成物 |
|---|---|---|
| `models` | 2 个模型：UpstreamRow（14 字段）、ReportTask（1 字段） | 各语言 dataclass/interface/struct/record |
| `endpoints` | 3 个端点：path / cnName / model / collection | `endpoints_generated.py`、TS/Go 端点表 |
| `errors` | 7 个异常类：category / retryable / hint / exitCode | `errors_generated.py` 的 `ERROR_CONTRACT`、各语言错误表 |

所有字段 nullable：required 约束的是上游响应，不是 SDK 反序列化；缺失字段降级为 `None`/`null`，原始 payload 保留在 `raw`。

## 生成物清单（11 份）

- Python：`models_generated.py` / `endpoints_generated.py` / `errors_generated.py`
- TypeScript：`src/types_generated.ts`
- Java：`src/main/java/com/xyj/TypesGenerated.java`
- Go：`types_gen.go`
- C#：`Xyj/TypesGenerated.cs`
- Rust：`src/types_generated.rs`
- C：`include/xyj_types.h` + `src/xyj_types.c`
- `contract/generated.json`：manifest（含 generator 自身 sha256、公开 API 摘要、每份产物 sha256）

C++ 不生成产物：header-only 薄封装复用生成的 C 库（同 altdatahub）。

## 改契约的流程

1. 编辑 `openapi/openapi.yaml`（含 `x-sdk-*` / `x-capabilities` 扩展）
2. `bash tools/gen_sdk_contract.sh`（重生成 `sdk.json` / `capabilities.json`）
3. `python tools/gen_code.py`（重生成 11 份）
4. 跑全语言回归 + `bash tools/gen_sdk_contract.sh --check` + `python tools/gen_code.py --check`
5. 提交时契约与生成物必须在同一批

## 共享 toolkit 基座

- 治理基线由 `tools/kit_sync.py` 从 `h1s97x/toolkit@data-sdk-v1.0.0` 同步：`contract/governance.json`、
  `tools/check_governance.py`、`contract/kit-pin.json`；CI 分别跑 `check_governance.py` 与 `kit_sync.py check` 防漂移。
- Python 共享层（`toolkit-data-sdk` / `data_sdk_kit`，纯标准库）以固定版本 vendor 在
  `vendor/toolkit-data-sdk/`，避免 CI 联网；`service/retry.py`、`service/usage.py`、`service/metrics.py`
  保持原模块与调用签名，内部委托 toolkit（`project="xyj-api"`，metrics 保持
  `include_product_code=False, breaker_label="capability"`）；`service/capabilities.py` 与 `service/server.py`
  用 toolkit 统一错误模型补 `exitCode`；`mcp/server.py` 使用 toolkit `McpServer` + `load_registry("contract/capabilities.json")`。
- TS 侧 `@h1s97x/data-sdk` 尚未发布到 npm / CNB 制品库，本仓 TS SDK 暂不改依赖，待 toolkit 发包后按
  `toolkit/docs/data-sdk/adoption.md` 切换。

## 手写层边界

生成器只产出**数据定义**（模型/端点/错误表）。协议逻辑仍是手写的：
`signature.py`（SHA1withRSA + 规范化）、`envelope.py`（信封）、`client.py`（编排）、
`transport.py`（传输接缝）、`verify.py`（验签）。这些由 `contract/vectors.json` 的
四组向量保证跨语言一致。

这样「数据」由生成器保证一致、「行为」由向量测试保证一致，两者分工明确。
