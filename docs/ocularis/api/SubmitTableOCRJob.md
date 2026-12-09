---
title: "SubmitTableOCRJob"
slug: /ocularis/api/SubmitTableOCRJob
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# SubmitTableOCRJob

> 异步表格识别任务提交（扩展能力）

<DebugButton action="SubmitTableOCRJob" />

## 接口描述

- Action：`SubmitTableOCRJob`
- 分类：ocr · Tier A
- 状态：已实现
- 频率限制：2 次/秒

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
| UseNewModel | 否 | Boolean |  |
| EnableTableCellCoord | 否 | Boolean |  |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 否 | String |  |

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
  "ImageBase64": "",
  "ImageUrl": "https://example.com/sample.png",
  "UseNewModel": false,
  "EnableTableCellCoord": true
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

- [BankCardOCR](./BankCardOCR.md)
- [BizLicenseOCR](./BizLicenseOCR.md)
- [BusinessCardOCR](./BusinessCardOCR.md)
