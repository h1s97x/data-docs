<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# DescribeVatInvoiceVerifyJob

## 接口描述

异步核验任务进度与逐条结果（扩展能力）

**价值**：票据识别或验真，输出结构化票面字段

### 适用场景

- 票据录入
- 发票验真

### 限制与前提

- 同票每日 5 次限查
- 验真依赖税局官方源可用

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
JobId | 是 | String | 任务 ID

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
JobId | 否 | String | 
Status | 否 | String | 
Total | 否 | Integer | 
Completed | 否 | Integer | 
Failed | 否 | Integer | 
Results | 否 | Array<BatchVerifyItemResult> | 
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
  "Total": 0,
  "Completed": 0,
  "Failed": 0,
  "Results": [],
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

- [BankSlipOCR](./BankSlipOCR.md)
- [CancelVatInvoiceVerifyJob](./CancelVatInvoiceVerifyJob.md)
- [DescribeVatInvoiceVerifyJobArchive](./DescribeVatInvoiceVerifyJobArchive.md)
