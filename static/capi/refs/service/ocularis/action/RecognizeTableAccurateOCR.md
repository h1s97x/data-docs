<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# RecognizeTableAccurateOCR

## 接口描述

表格识别 V3，返回单元格结构与 Excel Base64

**价值**：通用文字或图像识别能力

### 适用场景

- 图片内容识别
- 字段提取

### 限制与前提

- 识别结果受图片质量影响

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M
ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Results | 否 | Array<Object> | 识别结果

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
  "Results": []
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

- [AdvertiseOCR](./AdvertiseOCR.md)
- [ClassifyStoreName](./ClassifyStoreName.md)
- [GeneralAccurateOCR](./GeneralAccurateOCR.md)
