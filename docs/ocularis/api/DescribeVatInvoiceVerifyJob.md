---
title: "DescribeVatInvoiceVerifyJob"
slug: /ocularis/api/DescribeVatInvoiceVerifyJob
sidebar_position: 1
---

<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->


import DebugButton from '@site/src/components/DebugButton';

# DescribeVatInvoiceVerifyJob

> 异步核验任务进度与逐条结果（扩展能力）

<DebugButton action="DescribeVatInvoiceVerifyJob" />

## 接口描述

- Action：`DescribeVatInvoiceVerifyJob`
- 分类：verify · Tier A
- 状态：已实现
- 频率限制：20 次/秒

**目标读者**：财务系统开发者、风控运营

**价值**：票据识别或验真，输出结构化票面字段

### 适用场景

- 票据录入
- 发票验真

### 限制与前提

- 同票每日 5 次限查
- 验真依赖税局官方源可用

## 输入参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 是 | String | 任务 ID |

## 输出参数

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| JobId | 否 | String |  |
| Status | 否 | String |  |
| Total | 否 | Integer |  |
| Completed | 否 | Integer |  |
| Failed | 否 | Integer |  |
| Results | 否 | Array&lt;BatchVerifyItemResult&gt; |  |
| Error | 否 | Error |  |

### BatchVerifyItemResult

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| Index | 否 | Integer |  |
| Success | 否 | Boolean |  |
| Result | 否 | VatInvoiceVerifyNewResponse |  |
| Error | 否 | Error |  |
| RequestId | 否 | String |  |

### VatInvoice

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| InvoiceCode | 否 | String |  |
| InvoiceNo | 否 | String |  |
| InvoiceDate | 否 | String |  |
| InvoiceType | 否 | String |  |
| TotalAmount | 否 | String |  |
| TaxAmount | 否 | String |  |
| PurchaserName | 否 | String |  |
| PurchaserTaxCode | 否 | String |  |
| SellerName | 否 | String |  |
| SellerTaxCode | 否 | String |  |

### VehicleInvoiceInfo

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| VehicleType | 否 | String |  |
| PlateNo | 否 | String |  |
| EngineNo | 否 | String |  |
| Vin | 否 | String |  |

### UsedVehicleInvoiceInfo

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| VehicleType | 否 | String |  |
| PlateNo | 否 | String |  |
| EngineNo | 否 | String |  |
| Vin | 否 | String |  |

### PassInvoiceInfo

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| InvoiceNo | 否 | String |  |
| Amount | 否 | String |  |

### ElectronicTrainTicket

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| TicketNo | 否 | String |  |
| PassengerName | 否 | String |  |
| Amount | 否 | String |  |

### ElectronicAirTransport

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| TicketNo | 否 | String |  |
| PassengerName | 否 | String |  |
| Amount | 否 | String |  |

### FinancialBill

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| BillNo | 否 | String |  |
| Amount | 否 | String |  |

### Coordinate

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| X | 否 | Integer |  |
| Y | 否 | Integer |  |

### Visual

| 参数名 | 必选 | 类型 | 说明 |
|---|---|---|---|
| PngData | 否 | String |  |
| PdfData | 否 | String |  |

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
  "Total": 0,
  "Completed": 0,
  "Failed": 0,
  "Results": [],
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

- [BankSlipOCR](./BankSlipOCR.md)
- [CancelVatInvoiceVerifyJob](./CancelVatInvoiceVerifyJob.md)
- [DescribeVatInvoiceVerifyJobArchive](./DescribeVatInvoiceVerifyJobArchive.md)
