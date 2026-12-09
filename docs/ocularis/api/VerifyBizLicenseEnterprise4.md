---
title: "VerifyBizLicenseEnterprise4"
slug: /ocularis/api/VerifyBizLicenseEnterprise4
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# VerifyBizLicenseEnterprise4

> 营业执照企业四要素核验（未开通）

## 接口描述

- Action：`VerifyBizLicenseEnterprise4`
- 分类：audit · Tier E
- 状态：未开通
- 频率限制：20 次/秒

**目标读者**：企业服务开发者、风控运营

**价值**：对企业四要素做权威一致性核验

### 适用场景

- 企业实名认证
- 高风险业务准入

### 限制与前提

- 需外部工商数据源授权，默认未开通
- 调用返回 UnOpenError

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M |
| ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准 |
| Source | 否 | String |  |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Result | 否 | Object |  |
| RiskLevel | 否 | String |  |

## 示例

请求：

```json
{
  "ImageBase64": "",
  "ImageUrl": "https://example.com/sample.png",
  "Source": "tax-official"
}
```

响应（Response 内部）：

```json
{
  "Result": {},
  "RiskLevel": "LOW"
}
```

## 错误码

| 错误码 |
|---|
| `AuthFailure.InvalidAuthorization` |
| `AuthFailure.InvalidSecretId` |
| `AuthFailure.SecretIdNotFound` |
| `AuthFailure.SignatureExpire` |
| `AuthFailure.SignatureFailure` |
| `InvalidParameterValue.UnsupportedAction` |
| `InvalidParameterValue.InvalidParameterValueLimit` |
| `FailedOperation.DownLoadError` |
| `FailedOperation.EmptyImageError` |
| `FailedOperation.ImageDecodeFailed` |
| `FailedOperation.EngineRecognizeTimeout` |
| `FailedOperation.OcrFailed` |
| `FailedOperation.UnOpenError` |
| `FailedOperation.UnKnowError` |
| `LimitExceeded.TooLargeFileError` |
| `LimitExceeded.RequestLimitExceeded` |
| `LimitExceeded.QuotaExceeded` |
| `ResourceUnavailable.InternalError` |
| `FailedOperation.UnOpenError` |

## 相关接口

- [VerifyBizLicenseEnterprise3](./VerifyBizLicenseEnterprise3.md)
- [QueryEnterpriseBasicInfo](./QueryEnterpriseBasicInfo.md)
