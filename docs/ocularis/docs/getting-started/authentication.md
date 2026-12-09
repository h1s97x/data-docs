---
title: "authentication"
slug: /ocularis/docs/getting-started/authentication
sidebar_position: 1
---

# TC3 鉴权与 profile

Ocularis 使用腾讯云 API 3.0 的 TC3-HMAC-SHA256 签名，不再使用 `X-API-Key`。

## 服务端凭证

```bash
export OCULARIS_CREDENTIALS="secret-id:secret-key"
```

该变量是引擎侧凭证库，可包含多个 `SecretId:SecretKey` 条目。

## CLI profile

CLI 只在配置文件中保存非敏感项，SecretKey 存系统凭据库：

```bash
ocularis config init --profile uat --endpoint http://127.0.0.1:8003
ocularis auth add --profile uat
ocularis config use uat
ocularis auth status
```

环境变量覆盖优先级高于 profile：

- `OCULARIS_PROFILE`
- `OCULARIS_ENDPOINT`
- `OCULARIS_REGION`
- `OCULARIS_SECRET_ID`
- `OCULARIS_SECRET_KEY`

## 公共请求头

| Header | 说明 |
|---|---|
| `X-TC-Action` | Action 名 |
| `X-TC-Version` | `2026-12-01` |
| `X-TC-Region` | 地域，默认 `ap-local` |
| `X-TC-Timestamp` | UNIX 时间戳，偏差超过 300 秒过期 |
| `Authorization` | `TC3-HMAC-SHA256 ...` |
