---
title: "GenerateTextEmbedding"
slug: /ocularis/api/GenerateTextEmbedding
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# GenerateTextEmbedding

> 文本向量化，输出 embedding 与相似度分数

<DebugButton action="GenerateTextEmbedding" />

## 接口描述

- Action：`GenerateTextEmbedding`
- 分类：doc · Tier D
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：RAG 应用开发者

**价值**：为检索增强生成提供本地可控的文本向量入口

### 适用场景

- 文档切片向量化
- 语义去重与相似检索

### 限制与前提

- 依赖外部 embedding 端点，未配置返回 UnOpenError
- 不内置模型权重

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Text | 否 | String |  |
| Texts | 否 | Array&lt;String&gt; |  |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Embedding | 否 | Array&lt;Number&gt; |  |
| Scores | 否 | Array&lt;Number&gt; |  |

## 示例

请求：

```json
{
  "Text": "示例文本",
  "Texts": [
    "示例文本一",
    "示例文本二"
  ]
}
```

响应（Response 内部）：

```json
{
  "Embedding": [
    0.1,
    0.2,
    0.3
  ],
  "Scores": [
    0.95,
    0.8
  ]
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

- [GenerateVLEmbedding](./GenerateVLEmbedding.md)
- [RunRerank](./RunRerank.md)
