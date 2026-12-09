---
title: "IDCardOCR"
slug: /ocularis/api/IDCardOCR
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# IDCardOCR

> 大陆身份证识别（正反面），返回姓名、身份证号、住址等字段

<DebugButton action="IDCardOCR" />

## 接口描述

- Action：`IDCardOCR`
- 分类：ocr · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：实名认证开发者

**价值**：身份证字段自动录入，身份证号校验位校验

### 适用场景

- 实名认证信息预填
- 证件 OCR 与人工复核

### 限制与前提

- 仅识别不鉴伪，权威核验请用 audit 类接口
- 正反面需分别传入 CardSide

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |
| CardSide | 否 | String | FRONT 人像面，BACK 国徽面 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Name | 否 | String |  |
| Sex | 否 | String |  |
| Nation | 否 | String |  |
| Birth | 否 | String |  |
| Address | 否 | String |  |
| IdNum | 否 | String |  |
| Authority | 否 | String |  |
| ValidDate | 否 | String |  |
| AdvancedInfo | 否 | String |  |
| ReflectDetailInfos | 否 | Array&lt;ReflectDetailInfo&gt; |  |

## 示例

请求：

```json
{
  "ImageBase64": "",
  "ImageUrl": "https://example.com/sample.png",
  "CardSide": "FRONT"
}
```

响应（Response 内部）：

```json
{
  "Name": "",
  "Sex": "",
  "Nation": "",
  "Birth": "",
  "Address": "",
  "IdNum": "",
  "Authority": "",
  "ValidDate": "",
  "AdvancedInfo": "",
  "ReflectDetailInfos": []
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

- [MLIDPassportOCR](./MLIDPassportOCR.md)
- [RecognizeValidIDCardOCR](./RecognizeValidIDCardOCR.md)
