---
title: "GenerateVLEmbedding"
slug: /ocularis/api/GenerateVLEmbedding
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# GenerateVLEmbedding

> 向量与重排能力，先契约占位，需单独选 embedding 与 reranker

<DebugButton action="GenerateVLEmbedding" />

## 接口描述

- Action：`GenerateVLEmbedding`
- 分类：doc · Tier D
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：文档处理开发者

**价值**：把非结构化文档解析或抽取成结构化结果

### 适用场景

- 文档数字化
- 关键信息抽取

### 限制与前提

- 依赖外部 VLM 端点，未配置返回 UnOpenError
- 抽取结果建议人工复核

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

- [CropEnhanceImageOCR](./CropEnhanceImageOCR.md)
- [DescribeExtractDocAgentJob](./DescribeExtractDocAgentJob.md)
- [DescribeMarkEssayAgentJob](./DescribeMarkEssayAgentJob.md)
