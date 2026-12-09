---
title: "architecture"
slug: /ocularis/docs/explanation/architecture
sidebar_position: 1
---

# Ocularis 架构

```mermaid
flowchart LR
  Client[SDK / HTTP 客户端] --> Api[统一入口 POST /]
  Api --> Auth[TC3 验签]
  Auth --> Tenant[租户 密钥 配额 频控]
  Tenant --> Route[Action 注册表]
  Route --> Verify[核验域]
  Route --> Ocr[识别域]
  Route --> Doc[文档智能]
  Route --> Jobs[异步任务]
  Verify --> Sources[来源抽象 tax-official / 外部授权]
  Ocr --> Engines[RapidOCR 默认 / Paddle 可选]
  Doc --> Vlm[自建 vLLM PaddleOCR-VL]
  Jobs --> Store[(Postgres / SQLite)]
  Route --> Resp[Response 包裹 + RequestId]
  Spec[(spec 契约)] --> Route
  Spec --> SDK[SDK 与文档生成]
  Spec --> Gate[漂移门禁]
```

## 请求时序

```mermaid
sequenceDiagram
  participant C as 客户端
  participant A as POST /
  participant H as TC3 验签
  participant T as 配额与频控
  participant R as Action 注册表
  participant E as 引擎或来源
  participant O as 响应封装

  C->>A: X-TC-* + JSON Body
  A->>H: 校验签名 时间戳 版本
  H->>T: 校验租户 配额 频控
  T->>R: 按 X-TC-Action 分发
  R->>E: 调用引擎或来源
  E-->>R: 归一化结果
  R-->>O: Action 专属字段
  O-->>C: HTTP 200 + Response + RequestId
```

## 异步任务状态

```mermaid
stateDiagram-v2
  [*] --> PENDING
  PENDING --> RUNNING
  RUNNING --> SUCCEEDED
  RUNNING --> FAILED
  RUNNING --> CANCELED
  FAILED --> PENDING: retry
  SUCCEEDED --> EXPIRED: TTL
  CANCELED --> [*]
  EXPIRED --> [*]
```
