---
title: "compliance"
slug: /ocularis/docs/explanation/compliance
sidebar_position: 1
---

# 合规风险说明

自动化访问税局查验平台存在合规风险：

- 上游页面协议仅供学习研究，不得商用。
- 税局前端改版、验证码策略变化、反自动化门控都会影响稳定性。
- 同一发票自然日 5 次限查是硬保护，不应绕过。

生产使用前应评估官方授权渠道：

- 腾讯云 `VatInvoiceVerifyNew`
- 航信
- 百望
- 其他具备资质的发票权威库服务

默认 `Source=tax-official` 保留现有 Playwright 免费与当日票能力，但合规责任由部署方承担。可通过 `Source` 切换到外部授权源。
