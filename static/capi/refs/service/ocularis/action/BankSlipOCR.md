<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# BankSlipOCR

## 接口描述

银行回单识别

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
ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M
ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
TextDetections | 否 | Array<TextDetection> | 识别到的文本行
Language | 否 | String | 检测语言
Angle | 否 | Number | 旋转角度
PdfPageSize | 否 | Integer | PDF 页数，非 PDF 为 0

## 示例

请求：

```json
{
  "ImageBase64": "",
  "ImageUrl": "https://example.com/sample.png"
}
```

响应：

```json
{
  "TextDetections": [
    {
      "DetectedText": "示例文字",
      "Confidence": 99.5,
      "Polygon": [
        {
          "X": 10,
          "Y": 20
        },
        {
          "X": 200,
          "Y": 20
        },
        {
          "X": 200,
          "Y": 60
        },
        {
          "X": 10,
          "Y": 60
        }
      ]
    }
  ],
  "Language": "zh",
  "Angle": 0,
  "PdfPageSize": 0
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

- [CancelVatInvoiceVerifyJob](./CancelVatInvoiceVerifyJob.md)
- [DescribeVatInvoiceVerifyJob](./DescribeVatInvoiceVerifyJob.md)
- [DescribeVatInvoiceVerifyJobArchive](./DescribeVatInvoiceVerifyJobArchive.md)
