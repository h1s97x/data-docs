---
title: "批量列表"
slug: /invoice/api/verify-batch-list
sidebar_label: "批量列表 · GET /v1/verify/batch"
sidebar_position: 33
---

# GET /v1/verify/batch

列出当前批量任务（调试用）。

> 同时挂载于 `/verify/batch`。

## 响应

```json
{ "tasks": [ { "taskId": "t-xxxx", "status": "completed", "total": 2, "completed": 2, "failed": 0 } ] }
```

创建任务见 [批量创建](/docs/invoice/api/verify-batch)；查询单任务见 [批量进度](/docs/invoice/api/verify-batch-task)。
