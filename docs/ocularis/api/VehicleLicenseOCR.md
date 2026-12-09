---
title: "VehicleLicenseOCR"
slug: /ocularis/api/VehicleLicenseOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# VehicleLicenseOCR

> 行驶证识别

<DebugButton action="VehicleLicenseOCR" />

## 接口描述

- Action：`VehicleLicenseOCR`
- 分类：ocr · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：开发者

**价值**：把图片上的文字识别为可编辑文本或结构化字段

### 适用场景

- 表单录入
- 证件字段提取

### 限制与前提

- 识别结果受图片质量影响
- 字段级置信度见 FieldMeta

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| PlateNo | 否 | String |  |
| VehicleType | 否 | String |  |
| Owner | 否 | String |  |
| Address | 否 | String |  |
| UseCharacter | 否 | String |  |
| Model | 否 | String |  |
| Vin | 否 | String |  |
| EngineNo | 否 | String |  |
| RegisterDate | 否 | String |  |
| IssueDate | 否 | String |  |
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
  "PlateNo": "",
  "VehicleType": "",
  "Owner": "",
  "Address": "",
  "UseCharacter": "",
  "Model": "",
  "Vin": "",
  "EngineNo": "",
  "RegisterDate": "",
  "IssueDate": ""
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

- [BankCardOCR](./BankCardOCR.md)
- [BizLicenseOCR](./BizLicenseOCR.md)
- [BusinessCardOCR](./BusinessCardOCR.md)
