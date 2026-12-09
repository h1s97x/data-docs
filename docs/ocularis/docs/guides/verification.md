---
title: "verification"
slug: /ocularis/docs/guides/verification
sidebar_position: 1
---

# 发票核验指南

识别与核验是两个独立阶段。

1. 用 `VatInvoiceOCR` / `RecognizeGeneralInvoice` 从图片或 PDF 识别字段。
2. 用 `VatInvoiceVerifyNew` 提交字段核验。
3. 批量或文件任务通过 `SubmitVatInvoiceVerifyJob` / `DescribeVatInvoiceVerifyJob` 轮询。

## 来源切换

```bash
ocularis +verify --invoice-no 12345678 --date 2026-12-01 --source tax-official
ocularis +verify --invoice-no 12345678 --date 2026-12-01 --source tencent-verify
```

来源抽象见 [核验来源](../explanation/verify-sources.md)。合规风险见 [合规说明](../explanation/compliance.md)。

## 限查

同一发票自然日最多 5 次查验；计数键不含金额与校验码。超过限制返回 `FailedOperation.CountLimitError`。
