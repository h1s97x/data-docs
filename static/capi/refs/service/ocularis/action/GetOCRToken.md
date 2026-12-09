<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# GetOCRToken

## 接口描述

腾讯云架构专属接口，本项目不适用

**价值**：契约保留仅为 API 3.0 接口面兼容

### 适用场景

- 接口清单对照

### 限制与前提

- 腾讯云自身架构产物，本项目无对应实现
- 调用返回 UnOpenError

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Token | 否 | String | 

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Result | 否 | Object | 

## 示例

请求：

```json
{
  "Token": ""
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

- [GetOCRResult](./GetOCRResult.md)
