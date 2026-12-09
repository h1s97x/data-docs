---
title: "DescribeTableOCRJob"
slug: /ocularis/api/DescribeTableOCRJob
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# DescribeTableOCRJob

> 异步表格识别任务查询（扩展能力）

<DebugButton action="DescribeTableOCRJob" />

## 接口描述

- Action：`DescribeTableOCRJob`
- 分类：ocr · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：开发者

**价值**：把图片上的文字识别为可编辑文本或结构化字段

### 适用场景

- 表单录入
- 证件字段提取

### 限制与前提

- 识别结果受图片质量影响
- 字段级置信度见 FieldMeta

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 是 | String | 任务 ID |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 否 | String |  |
| Status | 否 | String |  |
| TableDetections | 否 | Array&lt;TableInfo&gt; |  |
| Data | 否 | String |  |
| Error | 否 | Error |  |

### TableInfo

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Cells | 否 | Array&lt;TableCell&gt; |  |
| TableCoordPoint | 否 | Array&lt;Coord&gt; |  |
| Type | 否 | Integer |  |

### TableCell

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Text | 否 | String |  |
| Confidence | 否 | Number |  |
| RowTl | 否 | Integer |  |
| ColTl | 否 | Integer |  |
| RowBr | 否 | Integer |  |
| ColBr | 否 | Integer |  |
| Type | 否 | String |  |
| Polygon | 否 | Array&lt;Coord&gt; |  |

### Coord

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| X | 否 | Integer |  |
| Y | 否 | Integer |  |

## 示例

请求：

```json
{
  "JobId": "job-20261209-000001"
}
```

响应（Response 内部）：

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

## 相关接口

- [BankCardOCR](./BankCardOCR.md)
- [BizLicenseOCR](./BizLicenseOCR.md)
- [BusinessCardOCR](./BusinessCardOCR.md)
