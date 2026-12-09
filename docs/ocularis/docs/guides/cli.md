---
title: "cli"
slug: /ocularis/docs/guides/cli
sidebar_position: 1
---

# CLI 使用指南

`ocularis` 是 Ocularis 的官方命令行客户端，面向人类与 AI Agent，只通过 `ocularis-sdk` 调用服务。

## 安装与配置

```bash
pip install -e ./sdks/server/python -e ./cli
ocularis config init --profile uat --endpoint http://127.0.0.1:8003
ocularis auth add --profile uat
ocularis --profile uat +capabilities
```

## 三层命令

```bash
# 高层快捷命令
ocularis +verify --invoice-no 12345678 --date 2026-12-01
ocularis +ocr --image /path/to/file.png
ocularis +job --job-id JOB_ID

# spec 生成的 Action 命令
ocularis ocr general-accurate --image-base64 '...'
ocularis verify vat-invoice-verify-new --invoice-no 12345678 --invoice-date 2026-12-01

# raw 调用
ocularis api call --action VatInvoiceVerifyNew --body '{"InvoiceNo":"12345678","InvoiceDate":"2026-12-01"}'
```

## 全局选项

全局选项必须放在子命令前：

```bash
ocularis --profile uat --format table +ocr --image /tmp/a.png
ocularis --profile uat --dry-run +verify --invoice-no 12345678 --date 2026-12-01
```

支持 `--format json|pretty|table|ndjson|csv`。

## 输出契约

见 [Agent 调用契约](../agent-contract.md)。完整命令列表见 [CLI 命令参考](../reference/cli-commands.md)。
