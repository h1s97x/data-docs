---
title: "GeneralBasicOCR"
slug: /ocularis/api/GeneralBasicOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# GeneralBasicOCR

> 通用印刷体识别（legacy），兼容旧版调用

<DebugButton action="GeneralBasicOCR" />

## 接口描述

- Action：`GeneralBasicOCR`
- 分类：general · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：存量开发者

**价值**：为存量调用方保留入口，新集成应使用 GeneralAccurateOCR

### 适用场景

- 旧系统平滑迁移
- 对精度要求不高的印刷体

### 限制与前提

- legacy 接口，不再演进
- 腾讯云已归入老客户续费类

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |
| LanguageType | 否 | String | 识别语言 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| TextDetections | 否 | Array&lt;TextDetection&gt; | 识别到的文本行 |
| Language | 否 | String | 检测语言 |
| Angle | 否 | Number | 旋转角度 |
| PdfPageSize | 否 | Integer | PDF 页数，非 PDF 为 0 |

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
  "LanguageType": "zh"
}
```

响应（Response 内部）：

```json
{
  "TextDetections": [
    {
      "DetectedText": "示例文字",
      "Confidence": 99.5,
      "Polygon": [
        {
          "X": 10,
          "Y": 20
        },
        {
          "X": 200,
          "Y": 20
        },
        {
          "X": 200,
          "Y": 60
        },
        {
          "X": 10,
          "Y": 60
        }
      ]
    }
  ],
  "Language": "zh",
  "Angle": 0,
  "PdfPageSize": 0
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

- [GeneralAccurateOCR](./GeneralAccurateOCR.md)
