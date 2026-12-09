---
title: "BankCardOCR"
slug: /ocularis/api/BankCardOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# BankCardOCR

> 银行卡识别，返回卡号、发卡行、卡类型与有效期

<DebugButton action="BankCardOCR" />

## 接口描述

- Action：`BankCardOCR`
- 分类：ocr · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：支付开发者、风控运营

**价值**：替代手工录入银行卡，并用 Luhn 校验即时发现错卡

### 适用场景

- 绑卡页 OCR 自动填充
- 银行卡四要素核验前的卡号提取

### 限制与前提

- 仅识别凸字卡号，芯片/磁条不读取
- Luhn 失败时 FieldMeta 标 FAIL
- BIN 表未命中时银行名为空

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| BankCardType | 否 | String |  |
| BankCardName | 否 | String |  |
| BankCardNo | 否 | String |  |
| ValidDate | 否 | String |  |
| BankName | 否 | String |  |
| FieldMeta | 否 | Array&lt;FieldMeta&gt; | 各字段的置信度与校验结果 |

### FieldMeta

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Name | 否 | String | 字段名 |
| Confidence | 否 | Number | 字段抽取置信度，0 至 1 |
| Validation | 否 | String | 校验结果，PASS / FAIL / UNCHECKABLE；无校验器时为空 |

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
  "BankCardType": "",
  "BankCardName": "",
  "BankCardNo": "",
  "ValidDate": "",
  "BankName": ""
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

- [ClassifyDetectOCR](./ClassifyDetectOCR.md)
- [VatInvoiceVerifyNew](./VatInvoiceVerifyNew.md)
