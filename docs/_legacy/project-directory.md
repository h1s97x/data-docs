---
title: "project directory"
slug: /_legacy/project-directory
sidebar_position: 1
---

# 项目目录

whccb 开发者体系下的全部项目。本站是**唯一统一文档站**，所有项目的文档都在这里。

| 项目 | 说明 | 文档入口 |
|---|---|---|
| xyj-api | 企业上下游 / 报告 · SHA1withRSA | [项目文档](/docs/xyj-api/) |
| altdatahub | 替代数据通 · 51 产品目录 | [项目文档](/docs/altdatahub/) |
| elecredit | 企业风控 · 10 端点 | [项目文档](/docs/elecredit/) |
| ocularis | 票据查验与文档识别 · 73 Action | [项目文档](/docs/ocularis/) |

## 接入新项目

项目接入遵循 [STANDARD.md](https://cnb.cool/h1s97x/whccb/ocularis/-/blob/main/STANDARD.md)：

1. Source 仓持有契约与手写 `docs/`
2. CI 导出脱敏快照（manifest + sha256）推送到本站 `projects/<name>/`
3. 在 `scripts/gen-nav.mjs` 的 `PROJECTS` 登记项目
4. 本站统一构建发布，不新建二级站点
