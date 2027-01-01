---
title: "批量取消"
slug: /invoice/api/verify-batch-cancel
sidebar_label: "批量取消 · DELETE /v1/verify/batch/{task_id}"
sidebar_position: 34
---

# DELETE /v1/verify/batch/&#123;task_id&#125;

取消运行中的任务，或删除已完成任务记录。

> 同时挂载于 `/verify/batch/{task_id}`。

## 路径参数

| 参数 | 说明 |
| --- | --- |
| `task_id` | 任务 ID |

## 响应

```json
{ "success": true }
```

任务不存在或已过期返回 `ResourceNotFound.Task`（404）。
