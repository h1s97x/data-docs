---
title: "visual invoke"
slug: /ocularis/docs/getting-started/visual-invoke
sidebar_position: 1
---

# 可视化调用

可视化调用面向有代码基础但还不想写集成代码的开发者。Ocularis 提供两种可视化入口：

1. 文档站内 [API Explorer](../reference/api-explorer.md)
2. 可导入 Postman 的 Collection

## API Explorer

API Explorer 是文档站内的静态页面，数据从 `spec/` 生成：

- Action 搜索
- 分类与实现状态筛选
- 输入/输出参数表
- 请求与响应示例
- curl / Python / TypeScript 代码片段复制

它不接收浏览器里的 SecretKey，也不在浏览器做 TC3 签名，定位是“理解 API + 生成调用样例”。

## Postman Collection

下载生成物：

```text
generated/tools/ocularis.postman_collection.json
```

导入 Postman 后，配置 Collection 变量：

| 变量 | 示例 | 说明 |
|---|---|---|
| `endpoint` | `http://127.0.0.1:8003` | 服务地址，不带路径 |
| `secretId` | `uat` | SecretId |
| `secretKey` | `uat-secret` | SecretKey |
| `region` | `ap-local` | 地域 |
| `timestamp` | 自动生成 | Pre-request script 写入 |
| `authorization` | 自动生成 | Pre-request script 写入 |

Collection 的 pre-request script 会生成 TC3-HMAC-SHA256 签名并写入 `X-TC-Timestamp` 和 `Authorization`。

> SecretKey 只建议放在 Postman 本地变量或环境变量中，不要写入 Collection 文件，也不要提交到仓库。

## 什么时候用哪种

- 想快速查字段、看示例：用 API Explorer。
- 想真实发请求并观察响应：用 Postman。
- 想写正式业务代码：用 [服务端 SDK](../guides/sdk-python.md)。
