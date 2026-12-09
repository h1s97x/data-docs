---
title: "deployment"
slug: /ocularis/docs/guides/deployment
sidebar_position: 1
---

# 部署指南

本仓库只维护 API 服务的镜像与本地编排，不再维护离线交付包。

## 构建镜像

```bash
docker build -t ocularis:latest .
```

根目录 `Dockerfile` 是唯一镜像构建入口。它会：

- 安装 Chromium 与 tesseract 系统依赖
- 从 pinned `tax-captcha/` submodule 内置验证码求解器
- 启动 `uvicorn ocularis.main:app`

## 本地编排

根目录 `docker-compose.yml` 只覆盖 engine + db：

```bash
cp .env.example .env
export OCULARIS_CREDENTIALS="secret-id:secret-key"
docker compose up -d
docker compose ps
```

前端 `InvoiceVision` 属于独立仓库，单独部署；生产环境的网关、TLS、登录与数据库策略由部署方自行决定。

## 凭据模型

- `OCULARIS_CREDENTIALS`：引擎侧凭证库，格式 `secret-id:secret-key`，可多个逗号分隔。
- API 调用使用 TC3-HMAC-SHA256 签名，不再使用共享 `X-API-Key`。

详见 [运维手册](../operations/runbook.md)。
