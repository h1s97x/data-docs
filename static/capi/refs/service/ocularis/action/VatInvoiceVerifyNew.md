<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# VatInvoiceVerifyNew

## 接口描述

增值税发票核验（新版），输入票面字段而非图片

**价值**：对接税局官方源核验收票面真伪，返回核验状态与来源

### 适用场景

- 报销系统发票验真
- 财务入账前自动核验

### 限制与前提

- 默认来源 tax-official，依赖税局平台可用
- 同一发票每天 5 次限查
- 需先 OCR 或从票面录入字段

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
InvoiceNo | 是 | String | 发票号码，8 位或全电 20 位
InvoiceDate | 是 | String | 开票日期，YYYY-MM-DD，默认不支持当天
InvoiceCode | 否 | String | 发票代码 10 或 12 位；全电为空
InvoiceKind | 否 | String | 票种代码 01/02/03/04/08/10/11/14/15/16/32
CheckCode | 否 | String | 校验码后 6 位，区块链后 5 位
Amount | 否 | String | 专票不含税金额；全电为价税合计
RegionCode | 否 | String | 通用机打电子发票必填，广东 4400 / 浙江 3300
SellerTaxCode | 否 | String | 通用机打电子发票与区块链发票必填
EnableCommonElectronic | 否 | Boolean | 是否开启通用机打电子发票
EnableTodayInvoice | 否 | Boolean | 是否允许查验当日发票
Source | 否 | String | 核验来源

## 输出参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
Invoice | 否 | VatInvoice | 发票基础要素
VehicleInvoiceInfo | 否 | VehicleInvoiceInfo | 
UsedVehicleInvoiceInfo | 否 | UsedVehicleInvoiceInfo | 
PassInvoiceInfoList | 否 | Array<PassInvoiceInfo> | 
ElectronicTrainTicket | 否 | ElectronicTrainTicket | 
ElectronicAirTransport | 否 | ElectronicAirTransport | 
FinancialBill | 否 | FinancialBill | 
Status | 否 | String | 
StatusDesc | 否 | String | 
Verified | 否 | Boolean | 
Source | 否 | String | 
VerifiedAt | 否 | String | 
Visual | 否 | Object | 

## 示例

请求：

```json
{
  "InvoiceNo": "12345678",
  "InvoiceDate": "2026-12-01",
  "InvoiceCode": "14403220921012345678",
  "InvoiceKind": "1",
  "CheckCode": "1234567890",
  "Amount": "100.00",
  "RegionCode": "110000",
  "SellerTaxCode": "91110108MA01ABCD2X",
  "EnableCommonElectronic": true,
  "EnableTodayInvoice": false,
  "Source": "tax-official"
}
```

响应：

```json
{
  "Invoice": "",
  "VehicleInvoiceInfo": "",
  "UsedVehicleInvoiceInfo": "",
  "PassInvoiceInfoList": [],
  "ElectronicTrainTicket": "",
  "ElectronicAirTransport": "",
  "FinancialBill": "",
  "Status": "SUCCEEDED",
  "StatusDesc": "查验通过",
  "Verified": true,
  "Source": "",
  "VerifiedAt": "2026-12-09T10:00:00Z",
  "Visual": {}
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
ResourceNotFound.NoInvoice | -
ResourceNotFound.NotSupportCurrentInvoiceQuery | -
FailedOperation.CountLimitError | -
FailedOperation.InvoiceMismatch | -
FailedOperation.CaptchaRequired | -
FailedOperation.InvoiceVoided | -
FailedOperation.InvoiceRedLettered | -
FailedOperation.InvoicePartiallyRedLettered | -
ResourceUnavailable.TaxNetworkError | -
InvalidParameterValue.TicketCodeParameterValueLimit | -
InvalidParameterValue.TicketDateParameterValueLimit | -
InvalidParameterValue.TicketSnParameterValueLimit | -
InvalidParameterValue.PriceOrVerificationParameterValueLimit | -

## 相关接口

- [VatInvoiceOCR](./VatInvoiceOCR.md)
- [RecognizeGeneralInvoice](./RecognizeGeneralInvoice.md)
- [SubmitVatInvoiceVerifyJob](./SubmitVatInvoiceVerifyJob.md)
