---
title: "sdk typescript"
slug: /ocularis/docs/guides/sdk-typescript
sidebar_position: 1
---

# 服务端 SDK：TypeScript

`@ocularis/sdk` 是**服务端 / Node.js SDK**，适用于后端工程师在服务端持有密钥并调用 Ocularis。它不是 Android/iOS 客户端 SDK；移动端接入见 [客户端 SDK](client-sdks.md)。

包名：`@ocularis/sdk` 3.0.0，源码位于 `sdks/server/typescript`。使用 Web Crypto 实现 TC3 签名，使用 `fetch` 发起请求。

## 调用

```ts
import { Credential, OcularisClient } from "@ocularis/sdk";
import type { GeneralAccurateOCRRequest } from "@ocularis/sdk";

const client = new OcularisClient(new Credential("secret-id", "secret-key"), {
  endpoint: "127.0.0.1",
  scheme: "http",
});
const request: GeneralAccurateOCRRequest = { ImageBase64: "..." };
const response = await client.GeneralAccurateOCR(request);
console.log(response.TextDetections);
```

每个 Action 都有 typed method；`client.call(action, request)` 保留为 raw API。

业务错误 `OcularisSDKError` 包含 `code`、`message`、`requestId`、`httpStatus`、`retryable`、`raw`。

模型从 `spec/` 生成，禁止手改。
