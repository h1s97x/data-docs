---
title: "RecognizeEncryptedIDCardOCR"
slug: /ocularis/api/RecognizeEncryptedIDCardOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# RecognizeEncryptedIDCardOCR

> 身份证安全加密识别，返回加密数据

<DebugButton action="RecognizeEncryptedIDCardOCR" />

## 接口描述

- Action：`RecognizeEncryptedIDCardOCR`
- 分类：ocr · Tier B
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：有安全资质的实名认证场景

**价值**：在具备安全资质时输出加密识别结果

### 适用场景

- 高安全等级实名认证

### 限制与前提

- 需外部安全资质与加密通道，未配置返回 UnOpenError
- 不伪造加密数据

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| EncryptedData | 否 | String |  |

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
  "EncryptedData": ""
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

- [IDCardOCR](./IDCardOCR.md)
- [RecognizeValidIDCardOCR](./RecognizeValidIDCardOCR.md)
