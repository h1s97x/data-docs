---
title: "vlm strategy"
slug: /ocularis/docs/explanation/vlm-strategy
sidebar_position: 1
---

# 自建 VLM 策略

文档智能 23 个 Action 采用自建多模态推理，数据不出域。

起步配置：

- 单卡 12–24GB（RTX 3060 / 4090 / A10）
- PaddleOCR-VL 0.9B，Apache-2.0
- vLLM / SGLang 提供 OpenAI 兼容 `/v1/chat/completions`

我们先覆盖多模态解析、文档抽取、试卷切题；表格输出采用 OTSL 中间语言，再由确定性代码转 HTML，合并单元格由代码计算，便于单测与审计。

向量、重排、答疑 Agent 先契约占位：

- `GenerateTextEmbedding`
- `GenerateVLEmbedding`
- `RunRerank`
- `QuestionAnswerAgent`

这些能力不是 VLM，需要单独选择 embedding / reranker / LLM。
