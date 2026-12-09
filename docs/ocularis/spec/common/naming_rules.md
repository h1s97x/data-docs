---
title: "naming rules"
slug: /ocularis/spec/common/naming_rules
sidebar_position: 1
---

# 命名规范与 Ocularis 映射

| 对象 | 规范 | 示例 |
|---|---|---|
| 仓库目录 | 保持 `/workspace`（git 远端改名由用户操作） | — |
| Python 服务端包 | 全小写 | `ocularis` |
| 引擎发行包 | PyPI | `ocularis` |
| Python SDK | PyPI | `ocularis-sdk` |
| TypeScript SDK | npm scoped | `@ocularis/sdk` |
| SDK 客户端类 | 产品名 + `Client` | `OcularisClient`、`AsyncOcularisClient` |
| Action 名 | 腾讯云原名或 `SubmitXxxJob` / `DescribeXxxJob` | `VatInvoiceVerifyNew` |
| Action 实现文件 | Action 转 snake_case | `vat_invoice_verify_new.py` |
| 请求与响应模型 | `ActionRequest` / `ActionResponse` | `VatInvoiceVerifyNewRequest` |
| 契约服务标识 | 小写 | `Service: ocularis` |
| 公共请求头 | 沿用 `X-TC-*` | `X-TC-Action` |
| API 版本 | 日期字符串 | `2026-12-01` |
| SDK 版本目录 | `v` + 无横线日期 | `v20261201` |
| JSON 字段 | PascalCase | `InvoiceNo`、`ImageBase64`、`RequestId` |
| Python 内部变量 | snake_case | `invoice_no`、`request_id` |
| 错误码 | 大类点明细 | `FailedOperation.InvoiceMismatch` |
| 任务状态 | 大写枚举 | `PENDING`、`RUNNING`、`SUCCEEDED`、`FAILED`、`CANCELED` |
| 引擎类 | 引擎名 + `Engine` | `RapidOCREngine`、`VlmEngine` |
| 来源名 | kebab-case | `tax-official`、`tencent-verify` |
| 环境变量 | `OCULARIS_` 前缀 | `OCULARIS_CREDENTIALS` |
| 镜像与命令行 | 小写 | `ocularis:latest`、`ocularis` |

## 禁止事项

- 禁止 `X-Action`、`/v1/*`、`API_KEYS`、`VERIFY_API_KEY`、`ImagePath`、`config` 包装对象。
- 禁止契约外字段；扩展字段必须在契约标注 `Extension: true`。
- 禁止日志输出 SecretKey、完整 Base64、身份证号。
