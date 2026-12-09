---
title: "demo"
slug: /ocularis/docs/getting-started/demo
sidebar_position: 1
---

# 体验 Demo

腾讯云的“体验 Demo”面向非开发者：打开网页，上传一张图片，立即看到识别结果。它只能用于体验，不能作为生产接入方式。

## Ocularis 当前状态

Ocularis 目前没有托管式公开 Demo。为了同时满足“不部署前端 Demo”和“能快速看到真实结果”，推荐用以下两种本地方式替代。

## 方式一：本地 UAT + CLI

启动本地服务后，用 CLI 调用一次真实 OCR：

```bash
ocularis config init --profile uat --endpoint http://127.0.0.1:8003
ocularis --profile uat --format json +ocr --image /path/to/image.png
```

详细步骤见 [本地 UAT](local-uat.md) 与 [CLI 指南](../guides/cli.md)。

## 方式二：可视化调用

如果你更关心请求字段和响应结构，直接用 [API Explorer](../reference/api-explorer.md) 或 Postman Collection，不需要先写业务代码。

## Demo 的限制

- 一次只处理一张图片。
- 不提供鉴权配置、批量任务、重试与配额管理。
- 不适合生产集成、压测或大批量调用。

正式接入请走 [服务端 SDK](../guides/sdk-python.md) 或 [CLI](../guides/cli.md)。
