---
title: "SubmitVatInvoiceVerifyJob"
slug: /ocularis/api/SubmitVatInvoiceVerifyJob
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# SubmitVatInvoiceVerifyJob

> 批量发票核验任务提交（异步），返回 JobId

<DebugButton action="SubmitVatInvoiceVerifyJob" />

## 接口描述

- Action：`SubmitVatInvoiceVerifyJob`
- 分类：verify · Tier A
- 状态：已实现
- 频率限制：2 次/秒

**目标读者**：财务系统开发者

**价值**：支持多票与多票文件异步核验，避免同步等待

### 适用场景

- 月度批量发票验真
- 多页 PDF 合订票批量处理

### 限制与前提

- 任务队列为进程内存态，重启后任务丢失
- 并发数受频控限制

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Invoices | 否 | Array&lt;VerifyInvoiceItem&gt; | 发票字段列表 |
| FileBase64 | 否 | String | 多票文件 Base64，≤50MB |
| Concurrency | 否 | Integer | 并发数 |
| RetryCount | 否 | Integer | 失败重试次数 |
| Source | 否 | String | 核验来源 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 否 | String |  |

### VerifyInvoiceItem

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| InvoiceNo | 是 | String | 发票号码，8 位或全电 20 位 |
| InvoiceDate | 是 | String | 开票日期，YYYY-MM-DD，默认不支持当天 |
| InvoiceCode | 否 | String | 发票代码 10 或 12 位；全电为空 |
| InvoiceKind | 否 | String | 票种代码 01/02/03/04/08/10/11/14/15/16/32 |
| CheckCode | 否 | String | 校验码后 6 位，区块链后 5 位 |
| Amount | 否 | String | 专票不含税金额；全电为价税合计 |

## 示例

请求：

```json
{
  "Invoices": [
    {
      "InvoiceNo": "12345678",
      "InvoiceDate": "2026-12-01",
      "InvoiceCode": "14403220921012345678",
      "TotalAmount": "100.00"
    }
  ],
  "FileBase64": "",
  "Concurrency": 2,
  "RetryCount": 1,
  "Source": "tax-official"
}
```

响应（Response 内部）：

```json
{
  "JobId": "job-20261209-000001"
}
```

## 错误码

| 错误码 |
|---|
| `AuthFailure.InvalidAuthorization` |
| `AuthFailure.InvalidSecretId` |
| `AuthFailure.SecretIdNotFound` |
| `AuthFailure.SignatureExpire` |
| `AuthFailure.SignatureFailure` |
| `InvalidParameterValue.UnsupportedAction` |
| `InvalidParameterValue.InvalidParameterValueLimit` |
| `FailedOperation.DownLoadError` |
| `FailedOperation.EmptyImageError` |
| `FailedOperation.ImageDecodeFailed` |
| `FailedOperation.EngineRecognizeTimeout` |
| `FailedOperation.OcrFailed` |
| `FailedOperation.UnOpenError` |
| `FailedOperation.UnKnowError` |
| `LimitExceeded.TooLargeFileError` |
| `LimitExceeded.RequestLimitExceeded` |
| `LimitExceeded.QuotaExceeded` |
| `ResourceUnavailable.InternalError` |

## 相关接口

- [DescribeVatInvoiceVerifyJob](./DescribeVatInvoiceVerifyJob.md)
- [RetryVatInvoiceVerifyJobItem](./RetryVatInvoiceVerifyJobItem.md)
- [VatInvoiceVerifyNew](./VatInvoiceVerifyNew.md)
