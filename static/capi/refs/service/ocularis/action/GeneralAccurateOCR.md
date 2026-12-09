<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->


# GeneralAccurateOCR

## 接口描述

通用文字识别（高精度版），输出逐行文字与坐标框

**价值**：把图片/PDF 上的印刷体文字变成可编辑文本，保留位置用于标红与定位

### 适用场景

- 合同/说明书批量电子化
- 图片内容检索与索引
- 前端高亮可疑字段

### 限制与前提

- 手写体识别率低于印刷体
- 倾斜>15° 建议先做方向校正
- 单图不超过 10M

## 输入参数

参数名 | 必选 | 类型 | 说明
--- | --- | --- | ---
ImageBase64 | 否 | String | 图片 Base64，编码后不超过 10M
ImageUrl | 否 | String | 图片 URL；与 ImageBase64 同时存在时以本字段为准
LanguageType | 否 | String | 识别语言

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
  "ImageUrl": "https://example.com/sample.png",
  "LanguageType": "zh"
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

- [GeneralBasicOCR](./GeneralBasicOCR.md)
- [RecognizeAgent](./RecognizeAgent.md)
- [AdvertiseOCR](./AdvertiseOCR.md)
