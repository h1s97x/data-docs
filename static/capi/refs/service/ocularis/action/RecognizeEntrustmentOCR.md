<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# RecognizeEntrustmentOCR

## 接口描述

托书（货运委托书）结构化识别（自有扩展能力，依赖外部 VLM）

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
ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M
ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准
SchemaId | 否 | String | 自定义输出结构模板 ID

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Result | 否 | Object | 结构化字段（委托人、受托人、起运地、目的地、货物信息等）

## 示例

请求：

```json
{
  "ImageBase64": "",
  "ImageUrl": "https://example.com/sample.png",
  "SchemaId": "default"
}
```

响应：

```json
{
  "Result": {}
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
