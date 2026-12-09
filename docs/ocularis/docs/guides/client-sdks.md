---
title: "client sdks"
slug: /ocularis/docs/guides/client-sdks
sidebar_position: 1
---

# 客户端 SDK

腾讯云文档中的“客户端 SDK”主要指 Android / iOS 平台SDK，面向客户端开发工程师。Ocularis 当前暂不提供 Android/iOS SDK。

## 为什么暂不开放

服务端 SDK 可以在后端安全持有 `SecretId` / `SecretKey`，并用 TC3-HMAC-SHA256 签名请求。移动端不同：

- App 安装包可以被反编译
- 硬编码 SecretKey 等于泄露长期凭据
- 直接签名会绕过后端配额、审计与权限策略

因此移动端 SDK 必须先有安全凭据模型。

## 前置条件

开放 Android/iOS SDK 前需要至少满足其中一种：

1. **STS / 临时凭证**
   - 服务端下发短期 `SecretId` / `SecretKey` / `Token`
   - 客户端使用 `X-TC-Token` 发起请求
   - 临时凭证过期后重新获取

2. **后端签名代理**
   - 客户端只调用业务后端
   - 后端持有长期密钥并完成 TC3 签名
   - 客户端不直接接触 Ocularis 凭据

3. **受控设备身份**
   - 应用签名、设备指纹、OAuth 身份绑定
   - 凭证与设备/会话绑定，降低泄露风险

## 现在怎么接入移动端

推荐把 Ocularis 调用放在你的业务后端：

```text
Android / iOS App
  → 你的业务后端
      → Ocularis SDK（TC3 签名）
          → Ocularis API
```

后端接入可参考 [Python SDK](sdk-python.md) 与 [TypeScript SDK](sdk-typescript.md)。

## 状态

| 平台 | 状态 | 说明 |
|---|---|---|
| Python SDK | 已提供 | 服务端 SDK |
| TypeScript SDK | 已提供 | 服务端 / Node.js SDK |
| CLI | 已提供 | 开发者工具，不属于 SDK |
| Android SDK | 暂未开放 | 需临时凭证或后端签名代理 |
| iOS SDK | 暂未开放 | 需临时凭证或后端签名代理 |
