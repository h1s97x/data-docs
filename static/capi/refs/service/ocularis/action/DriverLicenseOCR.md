<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# DriverLicenseOCR

## 接口描述

驾驶证识别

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
ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M
ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Name | 否 | String | 
Sex | 否 | String | 
Nationality | 否 | String | 
DateOfBirth | 否 | String | 
Address | 否 | String | 
IDCardNo | 否 | String | 
DriverLicenseNo | 否 | String | 
Class | 否 | String | 
ValidFrom | 否 | String | 
ValidTo | 否 | String | 
FieldMeta | 否 | Array<FieldMeta> | 各字段的置信度与校验结果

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
  "Name": "",
  "Sex": "",
  "Nationality": "",
  "DateOfBirth": "",
  "Address": "",
  "IDCardNo": "",
  "DriverLicenseNo": "",
  "Class": "",
  "ValidFrom": "",
  "ValidTo": ""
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
