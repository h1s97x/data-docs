---
title: "ocr"
slug: /ocularis/docs/guides/ocr
sidebar_position: 1
---

# OCR 使用指南

OCR 类 Action 只接受 `ImageBase64` 或 `ImageUrl`；两者同时存在时以 `ImageUrl` 为准。

## 通用文字识别

```bash
ocularis ocr general-accurate --image-base64 '...'
ocularis --profile uat +ocr --image /path/to/file.png
```

`GeneralAccurateOCR` 是腾讯云现行主推接口；`GeneralBasicOCR` 保留为 legacy。

## 表格识别

```bash
ocularis ocr recognize-table-accurate --image-base64 '...'
ocularis api call --action SubmitTableOCRJob --body '{"ImageBase64":"..."}'
ocularis +job --job-id JOB_ID
```

## 身份证识别

```bash
ocularis ocr id-card --image-base64 '...'
```

识别结果字段、必填项与错误码见 [API Reference](../reference/api/index.md)。
