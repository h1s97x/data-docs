<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# DescribeTableOCRJob

## 接口描述

异步表格识别任务查询（扩展能力）

**价值**：把图片上的文字识别为可编辑文本或结构化字段

### 适用场景

- 表单录入
- 证件字段提取

### 限制与前提

- 识别结果受图片质量影响
- 字段级置信度见 FieldMeta

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
JobId | 是 | String | 任务 ID

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
JobId | 否 | String | 
Status | 否 | String | 
TableDetections | 否 | Array<TableInfo> | 
Data | 否 | String | 
Error | 否 | Error | 

## 示例

请求：

```json
{
  "JobId": "job-20261209-000001"
}
```

响应：

```json
{
  "JobId": "job-20261209-000001",
  "Status": "SUCCEEDED",
  "TableDetections": [],
  "Data": "",
  "Error": {}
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

- [BankCardOCR](./BankCardOCR.md)
- [BizLicenseOCR](./BizLicenseOCR.md)
- [BusinessCardOCR](./BusinessCardOCR.md)
