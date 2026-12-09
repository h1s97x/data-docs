---
title: "RecognizeTableAccurateOCR"
slug: /ocularis/api/RecognizeTableAccurateOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# RecognizeTableAccurateOCR

> 表格识别 V3，返回单元格结构与 Excel Base64

<DebugButton action="RecognizeTableAccurateOCR" />

## 接口描述

- Action：`RecognizeTableAccurateOCR`
- 分类：general · Tier A
- 状态：已实现
- 频率限制：2 次/秒

**目标读者**：开发者

**价值**：通用文字或图像识别能力

### 适用场景

- 图片内容识别
- 字段提取

### 限制与前提

- 识别结果受图片质量影响

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Results | 否 | Array&lt;Object&gt; | 识别结果 |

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
  "Results": []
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

- [AdvertiseOCR](./AdvertiseOCR.md)
- [ClassifyStoreName](./ClassifyStoreName.md)
- [GeneralAccurateOCR](./GeneralAccurateOCR.md)
