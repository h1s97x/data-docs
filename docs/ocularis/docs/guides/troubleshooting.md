---
title: "troubleshooting"
slug: /ocularis/docs/guides/troubleshooting
sidebar_position: 1
---

# 常见问题

## `AuthFailure.SignatureFailure`

- 检查 SecretId/SecretKey 是否与服务端一致。
- 检查 `X-TC-Timestamp` 与服务器时间偏差是否超过 300 秒。
- 检查 Authorization 的 Credential scope 是否使用 `ocularis`。

## `FailedOperation.UnOpenError`

Action 未实现或未配置来源。先查：

```bash
ocularis +capabilities
```

文档智能需配置 VLM；核验/鉴伪需配置外部权威源。

## `GET /` 返回 Method Not Allowed 风格错误

统一入口只接受 `POST /`。辅助端点用 `GET /health`、`/ready`、`/capabilities`。

## OCR 识别失败

- 检查 `ImageBase64` / `ImageUrl` 是否二选一。
- Base64 图片不超过 10MB；文件不超过 50MB。
- URL 必须是 HTTPS，且不能指向私网地址。

## 验证码求解器异常

`GET /capabilities` 会返回当前生效的验证码求解器。SDK 缺失时会静默降级到 tesseract / ddddocr / 人工文件，部署时必须确认实际求解器。
