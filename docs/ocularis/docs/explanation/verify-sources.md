---
title: "verify sources"
slug: /ocularis/docs/explanation/verify-sources
sidebar_position: 1
---

# 核验来源抽象

`VatInvoiceVerifyNew` 通过 `Source` 参数选择来源。

| Source | 实现 | 默认 | 说明 |
|---|---|---|---|
| `tax-official` | Playwright 直连税局 | ✅ | 免费、可查当日，依赖税局前端与验证码求解器 |
| `tencent-verify` | 腾讯云发票核验 | 否 | 需配置腾讯云凭证，权威库源 |
| `aisino` / `baiwang` | 授权渠道预留 | 否 | 未配置返回 `FailedOperation.UnOpenError` |

浏览器源结果经映射层填充腾讯云票面结构；缺失字段留空并在契约中标注。

选择顺序与验证码求解器见 [核验流程](verify-flow.md)，合规风险见 [合规说明](compliance.md)。
