---
title: "spec"
slug: /ocularis/spec
sidebar_position: 1
---

# Ocularis 契约事实源

`spec/` 是服务端、SDK、文档与门禁的唯一事实源。对外字段、错误码、版本号、Action 命名都在这里定义。

- `common/`：公共参数、响应包裹、错误码、命名规范
- `verify/`：核验域 Action
- `ocr/`：识别域 Action
- `doc/`：文档智能 Action
- `audit/`：核验与鉴伪 Action
- `templates/`：结构化抽取 schema

每个 Action 契约记录 `Reference` 与 `FetchDate`。字段来自腾讯云公开文档；腾讯云没有的能力标注 `Extension: true`；已归入老客户续费的 `GeneralBasicOCR` 标注 `Legacy: true`。

生成命令：

```bash
python tools/build_action_specs.py
python tools/fetch_tencent_docs.py --check
python tools/validate_spec.py
```
