---
title: "access methods"
slug: /ocularis/docs/getting-started/access-methods
sidebar_position: 1
---

# 接入方式

Ocularis 参照腾讯云文档的组织方式，把“客户端”理解为**面向不同用户的接入路径**，而不是仓库里的 `clients/` 目录。

## 选择一条路径

| 路径 | 适合谁 | 能做什么 | 状态 |
|---|---|---|---|
| [体验 Demo](demo.md) | 非开发者、产品评估者 | 上传图片，快速看一次识别结果 | 当前用本地 UAT / CLI 替代 |
| [可视化调用](visual-invoke.md) | 开发初学者、API 调试者 | Postman / API Explorer 构造请求 | 已提供 Postman Collection 与静态 Explorer |
| [服务端 SDK](../guides/sdk-python.md) | 后端工程师 | 用 Python / TypeScript SDK 调用 | 已提供 |
| [客户端 SDK](../guides/client-sdks.md) | Android / iOS 工程师 | 在移动端集成能力 | 暂未开放，需先具备临时凭证或后端签名代理 |
| [开发者工具 CLI](../guides/cli.md) | 运维、脚本、Agent | 用 `ocularis` 命令调用任意 Action | 已提供 |

## 一句话区分

- **体验 Demo**：只体验，不用于开发。
- **可视化调用**：理解请求和响应，不写完整业务代码。
- **服务端 SDK**：正式后端集成，SecretKey 留在服务端。
- **客户端 SDK**：移动端集成，不应直接持有长期 SecretKey。
- **CLI**：开发者工具，不是客户端 SDK。

## 推荐顺序

1. 先看 [快速开始](quickstart.md) 跑通第一个请求。
2. 再看 [鉴权](authentication.md) 理解 TC3 签名。
3. 用 [可视化调用](visual-invoke.md) 查看 69 个 Action 的字段和示例。
4. 正式接入时选择 [服务端 SDK](../guides/sdk-python.md) 或 [CLI](../guides/cli.md)。

TypeScript 用户在正式接入时可选择 [TypeScript SDK](../guides/sdk-typescript.md)。
