---
title: "error codes"
slug: /ocularis/docs/reference/error-codes
sidebar_position: 1
---

> 本文件由 `tools/gen_docs.py` 从 `spec/` 生成，请勿手写。

# 错误码

业务错误统一返回 HTTP 200，错误码写在 `Response.Error.Code`。

| 错误码 | 分类 | 可重试 | 说明 |
|---|---|---|---|
| `AuthFailure.SignatureFailure` | AuthFailure | 否 | 签名校验失败 |
| `AuthFailure.SignatureExpire` | AuthFailure | 否 | 签名过期 |
| `AuthFailure.SecretIdNotFound` | AuthFailure | 否 | SecretId 不存在 |
| `AuthFailure.InvalidAuthorization` | AuthFailure | 否 | Authorization 格式不合法 |
| `AuthFailure.InvalidSecretId` | AuthFailure | 否 | SecretId 非法 |
| `AuthFailure.UnauthorizedOperation` | AuthFailure | 否 | 租户无权调用该 Action |
| `InvalidParameterValue.UnsupportedAction` | InvalidParameterValue | 否 | X-TC-Action 不受支持 |
| `InvalidParameterValue.UnsupportedVersion` | InvalidParameterValue | 否 | X-TC-Version 不受支持 |
| `InvalidParameterValue.InvalidParameterValueLimit` | InvalidParameterValue | 否 | 参数值错误 |
| `InvalidParameter.ConfigFormatError` | InvalidParameter | 否 | Config 不是合法 JSON |
| `FailedOperation.DownLoadError` | FailedOperation | 是 | 文件下载失败 |
| `FailedOperation.EmptyImageError` | FailedOperation | 否 | 图片内容为空 |
| `FailedOperation.ImageDecodeFailed` | FailedOperation | 否 | 图片解码失败 |
| `FailedOperation.ImageNoText` | FailedOperation | 否 | 未检测到文本 |
| `FailedOperation.EngineRecognizeTimeout` | FailedOperation | 是 | 引擎识别超时 |
| `FailedOperation.OcrFailed` | FailedOperation | 是 | OCR 识别失败 |
| `FailedOperation.UnOpenError` | FailedOperation | 否 | 服务未开通（含未实现能力与未配置外部源） |
| `FailedOperation.UnKnowError` | FailedOperation | 是 | 未知错误 |
| `FailedOperation.NoInvoice` | FailedOperation | 否 | 发票不存在 |
| `FailedOperation.InvoiceMismatch` | FailedOperation | 否 | 发票查验不一致 |
| `FailedOperation.CountLimitError` | FailedOperation | 否 | 当日查验次数已达上限 |
| `FailedOperation.CaptchaRequired` | FailedOperation | 否 | 需要验证码 |
| `FailedOperation.InvoiceVoided` | FailedOperation | 否 | 发票已作废 |
| `FailedOperation.InvoiceRedLettered` | FailedOperation | 否 | 发票已全额红冲 |
| `FailedOperation.InvoicePartiallyRedLettered` | FailedOperation | 否 | 发票已部分红冲 |
| `FailedOperation.TaxNetworkError` | FailedOperation | 是 | 税务局网络异常 |
| `FailedOperation.ImageSizeTooLarge` | FailedOperation | 否 | 图片尺寸过大 |
| `FailedOperation.UnKnowFileTypeError` | FailedOperation | 否 | 未知文件类型 |
| `FailedOperation.PDFParseFailed` | FailedOperation | 否 | PDF 解析失败 |
| `FailedOperation.JobStateError` | FailedOperation | 否 | 任务状态不允许该操作 |
| `LimitExceeded.TooLargeFileError` | LimitExceeded | 否 | 文件内容太大 |
| `LimitExceeded.RequestLimitExceeded` | LimitExceeded | 是 | 请求频率超限 |
| `LimitExceeded.QuotaExceeded` | LimitExceeded | 否 | 租户配额耗尽 |
| `ResourceUnavailable.InternalError` | ResourceUnavailable | 是 | 服务内部错误 |
| `ResourceNotFound.NoInvoice` | ResourceNotFound | 否 | 发票不存在 |
| `ResourceNotFound.JobNotFound` | ResourceNotFound | 否 | 任务不存在 |
| `ResourceNotFound.NotSupportCurrentInvoiceQuery` | ResourceNotFound | 否 | 不支持当日发票查询 |
| `ResourceNotFound.SchemaNotFound` | ResourceNotFound | 否 | schemaId 不存在 |
| `ResourceNotFound.NoAreaCode` | ResourceNotFound | 否 | 地区编码不存在 |
| `ResourcesSoldOut.ChargeStatusException` | ResourcesSoldOut | 否 | 计费状态异常 |
| `ResourceUnavailable.InArrears` | ResourceUnavailable | 否 | 账号欠费 |
| `ResourceUnavailable.ResourcePackageRunOut` | ResourceUnavailable | 否 | 资源包耗尽 |
