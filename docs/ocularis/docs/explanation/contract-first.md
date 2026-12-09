---
title: "contract first"
slug: /ocularis/docs/explanation/contract-first
sidebar_position: 1
---

# 契约优先

`spec/` 是 Ocularis 的唯一契约事实源。

```text
spec/*.yaml
  ├─ tools/validate_spec.py       契约校验
  ├─ tools/gen_docs.py            API Reference / 错误码 / 公共参数
  ├─ tools/gen_sdk.py             SDK models / client methods / manifest
  ├─ tools/gen_cli.py             CLI Action 目录与命令参考
  ├─ tools/gen_openapi.py         派生的完整 OpenAPI 视图
  └─ tests/test_contract.py       契约、注册表、能力发现一致性
```

生成物禁止手改，全部位于 `generated/` 与 `docs/reference/api/`，并随主仓提交。每次修改 Action 字段、错误码、频控或实现状态，都应改 `spec/`，再运行生成器，并通过 CI 漂移门禁。

辅助端点 OpenAPI 由 `scripts/export_openapi.py` 从 app 导出到 `generated/openapi/auxiliary.openapi.json`，只描述 `/health`、`/ready`、`/capabilities`，不是业务契约。
