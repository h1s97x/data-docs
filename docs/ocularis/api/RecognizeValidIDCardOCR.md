---
title: "RecognizeValidIDCardOCR"
slug: /ocularis/api/RecognizeValidIDCardOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# RecognizeValidIDCardOCR

> 身份证鉴伪版（未开通），返回风险提示

## 接口描述

- Action：`RecognizeValidIDCardOCR`
- 分类：ocr · Tier B
- 状态：未开通
- 频率限制：20 次/秒

**目标读者**：风控运营

**价值**：提供识别与风险提示，不提供权威核验

### 适用场景

- 证件风险初筛（需外部鉴伪能力）

### 限制与前提

- 需外部鉴伪能力，当前未实现
- 调用返回 UnOpenError

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Name | 否 | String |  |
| Sex | 否 | String |  |
| IDNum | 否 | String |  |
| RiskType | 否 | String |  |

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
  "Name": "",
  "Sex": "",
  "IDNum": "",
  "RiskType": ""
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
- [RecognizeEncryptedIDCardOCR](./RecognizeEncryptedIDCardOCR.md)
