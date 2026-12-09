---
title: "response envelope"
slug: /ocularis/docs/reference/response-envelope
sidebar_position: 1
---

> 本文件由 `tools/gen_docs.py` 从 `spec/` 生成，请勿手写。

# 响应结构

- 根节点：`Response`
- 业务错误 HTTP 状态码：`200`

| 字段 | 类型 | 始终存在 | 说明 |
|---|---|---|---|
| RequestId | String | 是 | 请求追踪 ID |
| Error | Error | 否 | 仅失败时返回 |

## Error 对象

| 字段 | 类型 | 说明 |
|---|---|---|
| Code | String |  |
| Message | String | reason 与 hint 拼入本字段 |
