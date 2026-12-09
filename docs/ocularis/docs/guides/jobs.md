---
title: "jobs"
slug: /ocularis/docs/guides/jobs
sidebar_position: 1
---

# 异步任务指南

长任务统一使用 `SubmitXxxJob` / `DescribeXxxJob` 命名。

## 提交与查询

```bash
ocularis api call --action SubmitTableOCRJob --body '{"ImageBase64":"..."}'
ocularis +job --job-id JOB_ID
ocularis api call --action DescribeTableOCRJob --body '{"JobId":"JOB_ID"}'
```

## 状态

| 状态 | 含义 |
|---|---|
| `PENDING` | 已提交，等待执行 |
| `RUNNING` | 执行中 |
| `SUCCEEDED` | 成功，结果可查询 |
| `FAILED` | 失败，返回错误码 |
| `CANCELED` | 已取消 |
| `EXPIRED` | 结果 TTL 过期 |

结果超过 TTL 后需要重新提交。任务状态机见 [架构说明](../explanation/architecture.md)。
