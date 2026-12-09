---
title: "first verify"
slug: /ocularis/docs/getting-started/first-verify
sidebar_position: 1
---

# 第一次发票核验

`VatInvoiceVerifyNew` 的输入是票面字段，不是图片。识别与核验分离：先识别字段，再提交核验。

## CLI

```bash
ocularis --profile uat --format json +verify \
  --invoice-no 12345678 \
  --date 2026-12-01 \
  --source tax-official
```

## 指定来源

| Source | 说明 |
|---|---|
| `tax-official` | 默认，Playwright 直连税局 |
| `tencent-verify` | 腾讯云发票核验，需要配置腾讯云凭证 |
| `aisino` / `baiwang` | 授权渠道预留，未配置返回 `FailedOperation.UnOpenError` |

## 输出

成功输出包含 `ok: true`、`action`、`request_id` 和 `data`。失败输出包含 `error.code`、`error.message`、`error.hint`。

核验类能力依赖权威数据源；自动化访问税局的合规风险见 [合规说明](../explanation/compliance.md)。
