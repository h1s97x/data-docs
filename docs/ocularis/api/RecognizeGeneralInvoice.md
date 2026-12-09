---
title: "RecognizeGeneralInvoice"
slug: /ocularis/api/RecognizeGeneralInvoice
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# RecognizeGeneralInvoice

> 通用票据识别（高级版），文件到字段

<DebugButton action="RecognizeGeneralInvoice" />

## 接口描述

- Action：`RecognizeGeneralInvoice`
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
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| InvoiceInfos | 否 | Array&lt;InvoiceInfo&gt; |  |
| Language | 否 | String |  |

### InvoiceInfo

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| InvoiceCode | 否 | String |  |
| InvoiceNo | 否 | String |  |
| InvoiceDate | 否 | String |  |
| TotalAmount | 否 | String |  |
| CheckCode | 否 | String |  |
| Kind | 否 | String |  |

## 示例

请求：

```json
{
  "ImageBase64": "",
  "ImageUrl": "https://example.com/sample.png"
}
```

响应（Response 内部）：

```json
{
  "InvoiceInfos": [],
  "Language": "zh"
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
