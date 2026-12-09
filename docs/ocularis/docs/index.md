---
title: "docs"
slug: /ocularis/docs
sidebar_position: 1
---

# Ocularis 文档

Ocularis 是腾讯云 API 3.0 风格的票据查验与文档识别平台：统一 `POST /` 入口，`X-TC-Action` 分发，TC3-HMAC-SHA256 签名，`Response` 包裹，`RequestId` 贯穿日志与错误。

## 选择接入方式

参照腾讯云文档的组织方式，Ocularis 把接入方式分为：

1. [体验 Demo](getting-started/demo.md)：不写代码的快速体验
2. [可视化调用](getting-started/visual-invoke.md)：API Explorer / Postman
3. [服务端 SDK](guides/sdk-python.md)：Python / TypeScript 正式集成
4. [客户端 SDK](guides/client-sdks.md)：Android / iOS，暂未开放
5. [开发者工具 CLI](guides/cli.md)：命令行与 Agent 调用

先看 [接入方式总览](getting-started/access-methods.md) 选择适合你的路径。

## 从哪里开始

1. [5 分钟快速开始](getting-started/quickstart.md)
2. [TC3 鉴权与 profile](getting-started/authentication.md)
3. [第一次发票核验](getting-started/first-verify.md)
4. [本地 UAT](getting-started/local-uat.md)

## 常用入口

- [API Explorer](reference/api-explorer.md)
- [OCR 使用指南](guides/ocr.md)
- [发票核验指南](guides/verification.md)
- [异步任务指南](guides/jobs.md)
- [CLI 使用指南](guides/cli.md)
- [API Reference](reference/api/index.md)
- [架构说明](explanation/architecture.md)
- [运维手册](operations/runbook.md)

## 事实源

`spec/` 是唯一契约事实源。API Reference、SDK 模型、CLI 命令、错误码表均从契约生成，禁止手工修改生成物。
