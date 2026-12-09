---
title: "BizLicenseOCR"
slug: /ocularis/api/BizLicenseOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# BizLicenseOCR

> 营业执照识别，返回企业名、统一社会信用代码、法人、经营范围等

<DebugButton action="BizLicenseOCR" />

## 接口描述

- Action：`BizLicenseOCR`
- 分类：ocr · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：企业服务开发者、风控运营

**价值**：把营业执照图片变成结构化企业字段，信用代码校验位即时验真

### 适用场景

- 企业入驻资质录入
- 工商信息预填与核对

### 限制与前提

- 信用代码校验只验格式与校验位，不查工商库
- 经营范围为长文本，版式差异大

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| BusinessName | 否 | String |  |
| CreditCode | 否 | String |  |
| LegalPerson | 否 | String |  |
| Address | 否 | String |  |
| BusinessScope | 否 | String |  |
| EstablishDate | 否 | String |  |
| OperatingPeriod | 否 | String |  |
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
  "BusinessName": "",
  "CreditCode": "",
  "LegalPerson": "",
  "Address": "",
  "BusinessScope": "",
  "EstablishDate": "",
  "OperatingPeriod": ""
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

- [QueryEnterpriseBasicInfo](./QueryEnterpriseBasicInfo.md)
- [ClassifyDetectOCR](./ClassifyDetectOCR.md)
