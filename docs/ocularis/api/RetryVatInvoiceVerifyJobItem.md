---
title: "RetryVatInvoiceVerifyJobItem"
slug: /ocularis/api/RetryVatInvoiceVerifyJobItem
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# RetryVatInvoiceVerifyJobItem

> 验证码回传重试单条（扩展能力）

<DebugButton action="RetryVatInvoiceVerifyJobItem" />

## 接口描述

- Action：`RetryVatInvoiceVerifyJobItem`
- 分类：verify · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：财务系统开发者、风控运营

**价值**：票据识别或验真，输出结构化票面字段

### 适用场景

- 票据录入
- 发票验真

### 限制与前提

- 同票每日 5 次限查
- 验真依赖税局官方源可用

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 是 | String | 任务 ID |
| Index | 是 | Integer |  |
| CaptchaCode | 是 | String |  |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 否 | String |  |
| Index | 否 | Integer |  |
| Status | 否 | String |  |

### TextDetection

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| DetectedText | 否 | String |  |
| Confidence | 否 | Number | 量程 0 至 100 |
| Polygon | 否 | Array&lt;Coord&gt; |  |
| ItemPolygon | 否 | ItemPolygon |  |
| AdvancedInfo | 否 | String |  |
| Words | 否 | Array&lt;WordInfo&gt; |  |

### ItemPolygon

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| X | 否 | Integer |  |
| Y | 否 | Integer |  |
| Width | 否 | Integer |  |
| Height | 否 | Integer |  |

### WordInfo

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| DetectedText | 否 | String |  |
| Confidence | 否 | Number |  |
| Polygon | 否 | Array&lt;Coord&gt; |  |

### Coord

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| X | 否 | Integer |  |
| Y | 否 | Integer |  |

## 示例

请求：

```json
{
  "JobId": "job-20261209-000001",
  "Index": 0,
  "CaptchaCode": ""
}
```

响应（Response 内部）：

```json
{
  "JobId": "job-20261209-000001",
  "Index": 0,
  "Status": "SUCCEEDED"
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

- [BankSlipOCR](./BankSlipOCR.md)
- [CancelVatInvoiceVerifyJob](./CancelVatInvoiceVerifyJob.md)
- [DescribeVatInvoiceVerifyJob](./DescribeVatInvoiceVerifyJob.md)
