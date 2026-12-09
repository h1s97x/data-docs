<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# VerifyBizLicenseEnterprise3

## 接口描述

营业执照企业二/三要素核验（未开通）

**价值**：对企业名称、法人、信用代码等要素做权威比对

### 适用场景

- 企业实名认证
- 对公账户开户审核

### 限制与前提

- 需外部工商数据源授权，默认未开通
- 调用返回 UnOpenError

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M
ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准
Source | 否 | String | 

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Result | 否 | Object | 
RiskLevel | 否 | String | 

## 示例

请求：

```json
{
  "ImageBase64": "",
  "ImageUrl": "https://example.com/sample.png",
  "Source": "tax-official"
}
```

响应：

```json
{
  "Result": {},
  "RiskLevel": "LOW"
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
FailedOperation.UnOpenError | -

## 相关接口

- [QueryEnterpriseBasicInfo](./QueryEnterpriseBasicInfo.md)
- [VerifyBizLicenseEnterprise4](./VerifyBizLicenseEnterprise4.md)
