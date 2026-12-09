<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# SubmitVatInvoiceVerifyJob

## 接口描述

批量发票核验任务提交（异步），返回 JobId

**价值**：支持多票与多票文件异步核验，避免同步等待

### 适用场景

- 月度批量发票验真
- 多页 PDF 合订票批量处理

### 限制与前提

- 任务队列为进程内存态，重启后任务丢失
- 并发数受频控限制

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Invoices | 否 | Array<VerifyInvoiceItem> | 发票字段列表
FileBase64 | 否 | String | 多票文件 Base64，≤50MB
Concurrency | 否 | Integer | 并发数
RetryCount | 否 | Integer | 失败重试次数
Source | 否 | String | 核验来源

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
JobId | 否 | String | 

## 示例

请求：

```json
{
  "Invoices": [
    {
      "InvoiceNo": "12345678",
      "InvoiceDate": "2026-12-01",
      "InvoiceCode": "14403220921012345678",
      "TotalAmount": "100.00"
    }
  ],
  "FileBase64": "",
  "Concurrency": 2,
  "RetryCount": 1,
  "Source": "tax-official"
}
```

响应：

```json
{
  "JobId": "job-20261209-000001"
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

- [DescribeVatInvoiceVerifyJob](./DescribeVatInvoiceVerifyJob.md)
- [RetryVatInvoiceVerifyJobItem](./RetryVatInvoiceVerifyJobItem.md)
- [VatInvoiceVerifyNew](./VatInvoiceVerifyNew.md)
