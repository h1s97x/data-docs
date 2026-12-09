---
title: "ExtractDocBasic"
slug: /ocularis/api/ExtractDocBasic
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# ExtractDocBasic

> 按 schema 抽取文档关键字段（基础版）

<DebugButton action="ExtractDocBasic" />

## 接口描述

- Action：`ExtractDocBasic`
- 分类：doc · Tier C
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：文档处理开发者

**价值**：从合同/表单中按指定字段抽取结构化结果

### 适用场景

- 合同要素抽取
- 表单字段自动录入

### 限制与前提

- 依赖外部 VLM 端点，未配置返回 UnOpenError
- 抽取结果需人工复核关键字段

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Result | 否 | Object | 结构化解析结果 |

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

- [ExtractDocAgent](./ExtractDocAgent.md)
- [ExtractDocMulti](./ExtractDocMulti.md)
- [MultimodalDocParse](./MultimodalDocParse.md)
