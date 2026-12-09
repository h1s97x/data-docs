---
title: "common parameters"
slug: /ocularis/docs/reference/common-parameters
sidebar_position: 1
---

> 本文件由 `tools/gen_docs.py` 从 `spec/` 生成，请勿手写。

# 公共参数

- Service：`ocularis`
- Version：`2026-12-01`
- Endpoint：`ocularis.local`
- 请求：`POST /`

## 请求头

| Header | 必选 | 类型 | 默认值 | 说明 |
|---|---|---|---|---|
| `X-TC-Action` | 是 | String | - | Action 名称，取自 spec/&#123;verify,ocr,doc,audit&#125;/*.yaml |
| `X-TC-Version` | 是 | String | - | API 版本，固定 2026-12-01 |
| `X-TC-Region` | 否 | String |  | 地域，当前接受 ap-local 或空 |
| `X-TC-Timestamp` | 是 | Integer | - | UNIX 秒级时间戳，偏差超过 300 秒签名过期 |
| `Authorization` | 是 | String | - | TC3-HMAC-SHA256 签名串 |
| `X-TC-Token` | 否 | String | - | 临时凭证 Token，保留字段暂不实现 |
| `X-TC-Language` | 否 | String | zh-CN | 返回语言 |

## 签名

- 算法：`TC3-HMAC-SHA256`
- SignedHeaders：content-type, host
- 时间容差：300 秒
- Credential scope 后缀：`tc3_request`
