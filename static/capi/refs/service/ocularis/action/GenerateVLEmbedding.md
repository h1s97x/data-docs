<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# GenerateVLEmbedding

## 接口描述

向量与重排能力，先契约占位，需单独选 embedding 与 reranker

**价值**：把非结构化文档解析或抽取成结构化结果

### 适用场景

- 文档数字化
- 关键信息抽取

### 限制与前提

- 依赖外部 VLM 端点，未配置返回 UnOpenError
- 抽取结果建议人工复核

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Text | 否 | String | 
Texts | 否 | Array<String> | 

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Embedding | 否 | Array<Number> | 
Scores | 否 | Array<Number> | 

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

响应：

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

错误码 | 描述
--- | ---
AuthFailure.InvalidAuthorization | -
AuthFailure.InvalidSecretId | -
AuthFailure.SecretIdNotFound | -
AuthFailure.SignatureExpire | -
AuthFailure.SignatureFailure | -
InvalidParameterValue.UnsupportedAction | -
InvalidParameterValue.InvalidParameterValueLimit | -
FailedOperation.DownLoadError | -
FailedOperation.EmptyImageError | -
FailedOperation.ImageDecodeFailed | -
FailedOperation.EngineRecognizeTimeout | -
FailedOperation.OcrFailed | -
FailedOperation.UnOpenError | -
FailedOperation.UnKnowError | -
LimitExceeded.TooLargeFileError | -
LimitExceeded.RequestLimitExceeded | -
LimitExceeded.QuotaExceeded | -
ResourceUnavailable.InternalError | -

## 相关接口

- [CropEnhanceImageOCR](./CropEnhanceImageOCR.md)
- [DescribeExtractDocAgentJob](./DescribeExtractDocAgentJob.md)
- [DescribeMarkEssayAgentJob](./DescribeMarkEssayAgentJob.md)
