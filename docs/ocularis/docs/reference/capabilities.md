---
title: "capabilities"
slug: /ocularis/docs/reference/capabilities
sidebar_position: 1
---

# 能力发现

`GET /capabilities` 返回：

- `Service`：`ocularis`
- `Version`：`2026-12-01`
- `Actions`：全部 Action 的名称、分类、实现状态、频控、Tier、legacy/extension 标记
- `Captcha`：当前生效的验证码求解器、来源、版本、降级状态与原因
- `VerifySource`：当前核验来源配置

示例：

```bash
curl http://127.0.0.1:8003/capabilities
```

调用方应在启动时读取能力发现，避免调用未实现 Action 后再处理 `FailedOperation.UnOpenError`。

未实现的 Action 统一返回：

```json
{"Response":{"Error":{"Code":"FailedOperation.UnOpenError","Message":"服务未开通"},"RequestId":"..."}}
```
