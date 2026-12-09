---
title: "STANDARD"
slug: /ocularis/STANDARD
sidebar_position: 1
---

# 开发者平台规范（STANDARD）

> 本文件是整个 whccb 开发者体系的**规范正文**：定义仓库角色、契约、生成、快照、分发与治理。
> 参考腾讯云 API 3.0 规范与 Stripe 文档管线，但只抄机制，不抄规模。
> 所有仓库的 README / 交接文档都应链接到这里。本文件变更需经评审。

## 0. 总原则

1. **契约即产品**：接口的机器可读定义是唯一事实源；文档、SDK、CLI、Explorer 都是它的编译产物。
2. **文档是编译产物，不是手抄资产**：能从契约生成的绝不手写；手写只写"为什么/什么时候用/坑在哪"。
3. **质量是门禁，不是倡议**：元数据缺失、doc string 为空、快照校验失败一律 CI 失败，不靠自觉。
4. **单一事实源（SSOT）**：源码仓持有契约与手写文档；文档站只消费快照，永不反向编辑。
5. **多 Surface 消费**：同一源同时服务人（HTML）、工具（Markdown）、Agent（bot Markdown + `llms.txt` 策略层）。
6. **可追溯**：RequestId 贯穿调用链；每个变更有独立 changelog URL；破坏性变更必须标注并可回滚。

## 1. 仓库角色模型

每个仓库必须归入且仅归入一种角色，角色声明写在 README 第一行：

| 角色 | 持有 | 负责 | 禁止 |
|---|---|---|---|
| **Source（源码仓）** | 契约 + 实现 + 手写 `docs/` | 编译产物、导出快照 | 不放站点配置、不做发布 |
| **Site（统一文档站）** | 所有 Source 的快照 + 站点配置 + 导航 | 构建并发布**唯一**文档站 | 不复制源码仓正文、不改契约、不建二级站 |

**不设独立 Portal 仓库**：门户是 Site 的一个频道，不是独立仓库。参照腾讯云——
一个站点内用导航区分「文档中心 / API 中心 / SDK 中心 / 入门中心」，用户永远不需要知道内部有几个仓库。

**当前归位**：
- Source：`ocularis`、`invoice-verify-engine`、`altdatahub`、`elecredit`、`xyj-api`、`InvoiceVision`
- Site：`data-docs`（唯一统一站，VitePress）
- 过渡：`developer-docs`、`altdatahub-docs` 为历史站点，逐步归档为跳转页

### 1.1 Site 内部频道

统一站必须提供以下频道（用导航分区实现，不拆仓库）：

| 频道 | 内容 | 数据来源 |
|---|---|---|
| 项目目录 | 有哪些项目、状态、入口 | `projects.yaml`（从 Source 快照生成） |
| API 中心 | 各项目 API 参考与概览 | 各 Source 契约 |
| 产品文档 | 各项目完整指南、架构、流程 | 各 Source 脱敏快照 |
| SDK 中心 | 多语言 SDK 入口 | 各 Source 契约派生的 SDK 清单 |
| 工具 | Explorer / API Tester / CLI | 各 Source 派生数据 |

新项目接入前必须先声明角色，不允许"既是源码仓又是文档站"，不允许新建第二个 Site。

## 2. 契约层协议

### 2.1 契约格式

按项目形态选一种，不允许自定义第四种：

| 项目形态 | 契约文件 | 生成器 |
|---|---|---|
| Web API 服务 | `openapi/openapi.yaml` 或 `contracts/openapi.json` | Redocly / 自研 gen |
| YAML Action 契约 | `spec/*/*.yaml` | `tools/gen_*.py` |
| SDK 协议 | `contract/sdk.json` + `catalog/products.json` | `tools/gen_code.py` |

### 2.2 接口元数据（强制）

每个对外接口/Action 必须包含以下元数据（字段名为建议，各形态可映射到对应 key）：

```yaml
Summary: 一句话用途                    # What
Audience: [开发者, 风控运营]           # Who
Value: 解决什么问题                    # Why
Scenarios:                             # When + Where
  - 具体使用场景
Limitations:                           # 边界与前提
  - 限制、依赖、降级条件
RelatedActions: [OtherAction]          # 导航
```

**门禁规则**：`Summary` / `Scenarios` / `Limitations` 任一为空 → CI 失败。
借鉴 Stripe 的 `empty_doc_string` lint：公开字段、错误码、枚举值无描述同样失败。

### 2.3 错误码

- 错误码定义在 Source 仓的 `spec/common/error_codes.yaml` / `contracts/errors.yaml`
- 每个错误码必须含：`Code` / `含义` / `常见原因` / `处理建议`
- Site 从快照生成错误码页，不手写

## 3. 编译层协议

### 3.1 生成器

每个 Source 仓至少提供：

```
tools/validate_*.py       # 契约 + 元数据校验，--check 模式
tools/gen_*.py            # 从契约生成文档/SDK/CLI，--check 模式
tools/export_snapshot.py  # 导出脱敏快照（见第 4 节）
```

所有生成器必须支持 `--check`：不写文件，只比对，不一致退出码 1。

### 3.2 生成清单

| 产物 | 来源 | 消费者 |
|---|---|---|
| API 概览 + 接口页 | 契约 + 元数据 | 人 |
| SDK（多语言）+ CLI | 契约 | 开发者 |
| Postman / Explorer 数据 | 契约 + Example | 调试 |
| `llms.txt` / `.md` surface | 契约 + 元数据 + 策略层 | Agent |
| 快照 | 手写文档 + 契约 + 脱敏 | Site |

## 4. 快照协议（Source → Site 唯一通道）

### 4.1 目录约定

```
Source:  contract/snapshot/    或  docs/snapshot/
Site:    upstream/
```

### 4.2 manifest.json（标准格式）

```json
{
  "schema_version": "1.0",
  "source": {
    "repo": "h1s97x/whccb/<name>",
    "commit": "<full sha>",
    "exported_at": "&lt;ISO8601&gt;"
  },
  "files": [
    {"path": "relative/path.md", "sha256": "<hex>", "redactions": ["host", "token"]}
  ]
}
```

### 4.3 规则

- 快照必须脱敏：内网 IP、凭据、真实域名替换为 `&lt;EDS_HOST&gt;` 等占位符
- `Site` 的 `build_docs.py --check` 校验：文件存在、sha256 一致、无未脱敏内容
- 手写文档永远改 Source 仓的 `docs/`，不直接改 Site 的 `upstream/`
- push 冲突重试 3 次；内容未变 skip

## 5. 分发层协议

### 5.1 项目目录频道（取代独立 Portal）

```
projects.yaml             # 项目注册表：name / repo / specs / note
guide/project-directory.md # 由 projects.yaml 生成的项目目录页
guide/api-center.md        # 由各 Source 契约生成的 API 中心页
```

目录页只放链接与状态，不复制正文；API 中心只放生成的参考入口。

### 5.2 Site（统一文档站）

栏目结构按第 1.1 节的五个频道组织；每项目下分：

```
projects/<name>/README.md       # 快照：项目文档首页
projects/<name>/guide/          # 快照：项目指南
projects/<name>/api/            # 快照：项目 API 文档
projects/<name>/manifest.json   # 快照清单
```

站点级生成页与手写页分目录：

```
docs/api/index.md         # 手写总览
docs/api/endpoints.md     # 生成，勿手改
docs/guides/              # 手写
docs/llms.txt             # 生成
```

### 5.3 多 Surface（Agent 时代）

| Surface | 实现 | 要求 |
|---|---|---|
| HTML | 常规站点 | 三栏可读、代码可复制 |
| Markdown | URL 后加 `.md` | 同等内容、更少 token |
| Bot Markdown | user-agent 识别 | Markdown + preamble（CLI 安装 / agent setup） |
| `llms.txt` | 生成 | 不仅列链接，必须含**推荐策略**：新接口优先、legacy 禁用、迁移指令 |

## 6. 治理层协议

### 6.1 CI 门禁（每个 Source 仓）

```yaml
- 契约与元数据校验（--check）
- 生成物一致性校验（--check）
- 快照 sha256 与脱敏校验
- 文档链接校验
- 站点 strict 构建
```

### 6.2 首次成功路径

- 文档示例里的 sandbox key / 测试凭据必须可直接运行（或明确标注获取方式）
- 不要求先注册才能跑通第一次调用
- API Tester / Explorer 提供免签名调试或浏览器内签名

### 6.3 变更与回滚

- 每个接口变更有独立 changelog URL
- Breaking change 显式标注
- 版本升级提供回滚窗口

## 7. 接入检查清单

新项目接入前逐项确认：

- [ ] README 第一行声明角色（Source / Site；不设 Portal）
- [ ] 契约格式符合第 2.1 节三种之一
- [ ] 每个接口有完整元数据（第 2.2 节）
- [ ] 错误码含含义与处理建议（第 2.3 节）
- [ ] 生成器支持 `--check`（第 3.1 节）
- [ ] 快照导出与 manifest 符合第 4 节
- [ ] Site 三大板块结构与生成/手写分离（第 5.2 节）
- [ ] 至少提供 HTML + Markdown + llms.txt 三种 Surface（第 5.3 节）
- [ ] CI 门禁五件套齐全（第 6.1 节）

## 8. 参考

- 腾讯云 API 3.0：签名 TC3-HMAC-SHA256、requestId 全链路、API Explorer、文档 5W1H
- Stripe 文档管线：OpenAPI 单一源、`empty_doc_string` lint、三种 rendition、`llms.txt` 推荐策略
- 本体系内部样板：`ocularis`（Source 样板）、`data-docs`（Site 样板）
