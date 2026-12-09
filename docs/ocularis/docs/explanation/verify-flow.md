---
title: "verify flow"
slug: /ocularis/docs/explanation/verify-flow
sidebar_position: 1
---

# 查验流程与风险说明

## 核验来源

`VatInvoiceVerifyNew` 的输入是票面字段而非图片，识别与核验分离：

1. 识别：`VatInvoiceOCR` / `RecognizeGeneralInvoice` / `FileBase64` 拆票
2. 核验：`VatInvoiceVerifyNew`，按 `Source` 参数选择来源

来源：

| Source | 实现 | 默认 |
|---|---|---|
| `tax-official` | Playwright 直连税局，免费、可查当日、验证码由 `tax-captcha` 求解 | ✅ |
| `tencent-verify` | 腾讯云 `VatInvoiceVerifyNew`，需 `TENCENT_SECRET_ID/KEY` | 否 |
| `aisino` / `baiwang` | 授权渠道预留，未配置返回 `FailedOperation.UnOpenError` | 否 |

## 验证码求解器选择顺序

显式配置（`OCULARIS_CAPTCHA_SOLVER_PROVIDER` / `OCULARIS_CAPTCHA_SOLVER_URL`）→ `tax-captcha` pinned submodule SDK → tesseract → ddddocr → 人工文件。旧 `CAPTCHA_SOLVER_*` 不再是服务端配置；桥接层只在调用 tax-captcha SDK 时做内部转换。

`GET /capabilities` 的 `Captcha` 字段返回真实状态：

```json
{"Solver":"TaxCaptchaSolver","Source":"submodule","Version":"0.1.0","Degraded":false,"Reason":"","Chain":["tax-captcha","tesseract","ddddocr","manual"]}
```

部署时必须确认 `Source` 与 `Degraded`。样本回归见 `scripts/tax_captcha_regression.sh`，样本不从主仓默认工作树拉取。

## 限查与缓存

同票自然日 5 次限查在引擎调用前原子计数，计数键不含金额与校验码；结果缓存保留 TTL。

## 合规风险

自动化访问税局查验平台的合规风险（上游协议仅供学习研究、不得商用）在本轮代码范围之外。生产使用前应评估官方授权渠道（航信 / 百望 / 腾讯云等）。合规边界见 [合规说明](compliance.md)。
