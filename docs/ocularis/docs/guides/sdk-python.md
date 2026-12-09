---
title: "sdk python"
slug: /ocularis/docs/guides/sdk-python
sidebar_position: 1
---

# 服务端 SDK：Python

`ocularis-sdk` 是**服务端 SDK**，适用于后端工程师在服务端持有密钥并调用 Ocularis。它不是 Android/iOS 客户端 SDK；移动端接入见 [客户端 SDK](client-sdks.md)。

包名：`ocularis-sdk` 3.0.0，源码位于 `sdks/server/python`。当前目录结构为 `ocularis_sdk.common` + `ocularis_sdk.ocularis.v20261201`。

## 调用

```python
from ocularis_sdk import Credential, ClientProfile, HttpProfile, OcularisClient
from ocularis_sdk.ocularis.v20261201 import models

client = OcularisClient(
    Credential("secret-id", "secret-key"),
    profile=ClientProfile(http_profile=HttpProfile(endpoint="127.0.0.1", scheme="http")),
)
request = models.GeneralAccurateOCRRequest()
request.ImageBase64 = "..."
response = client.GeneralAccurateOCR(request)
print(response.TextDetections)
```

每个 Action 都有 typed method；`client.call(action, request)` 保留为 raw API。

## 错误处理

SDK 将 `Response.Error` 转成 `OcularisSDKException`，包含 `code`、`message`、`request_id`、`http_status`、`retryable`、`raw`。未实现能力为 `FailedOperation.UnOpenError`。

模型从 `spec/` 生成，禁止手改。
