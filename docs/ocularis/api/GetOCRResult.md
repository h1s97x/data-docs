---
title: "GetOCRResult"
slug: /ocularis/api/GetOCRResult
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# GetOCRResult

> 腾讯云架构专属接口，本项目不适用

## 接口描述

- Action：`GetOCRResult`
- 分类：other · Tier F
- 状态：未开通
- 频率限制：20 次/秒

**目标读者**：迁移评估者

**价值**：契约保留仅为 API 3.0 接口面兼容

### 适用场景

- 接口清单对照

### 限制与前提

- 腾讯云自身架构产物，本项目无对应实现
- 调用返回 UnOpenError

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Token | 否 | String |  |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Result | 否 | Object |  |

## 示例

请求：

```json
{
  "Token": ""
}
```

响应（Response 内部）：

```json
{
  "Result": {}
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

- [GetOCRToken](./GetOCRToken.md)
