# data-docs

whccb 开发者体系统一工作文档站（Docusaurus 3），站点地址：<https://h1s97x.github.io/data-docs/>。

站点汇聚平台规范、接入指南、API 参考与工作文档，包含 6 个项目板块：

| 项目 | 内容 | 入口 |
|------|------|------|
| `invoice` | 发票查验引擎（原 `invoice-docs` 站点） | `/docs/invoice` |
| `haina` | 海纳平台文档 · OneFolio（原 `haina-docs` 站点） | `/docs/haina` |
| `elecredit` | 企业风控（原 `elecredit-docs` 站点 + 主仓快照） | `/docs/elecredit` |
| `altdatahub` | 替代数据通（原 `altdatahub-docs` 站点 + 主仓快照） | `/docs/altdatahub` |
| `ocularis` | 票据查验与 OCR（主仓快照） | `/docs/ocularis` |
| `xyj-api` | 上下游发票协议（主仓快照） | `/docs/xyj-api` |

原独立文档仓 `invoice-docs`、`haina-docs`、`elecredit-docs`、`altdatahub-docs` 的站点内容已全部迁入本仓
`docs/<project>/`，旧仓已归档/删除，本仓成为唯一文档站。迁移映射见 [`docs/MIGRATION_MAP.md`](docs/MIGRATION_MAP.md)。

## 目录结构

| 路径 | 说明 |
|------|------|
| `docs/` | 统一文档站正文：平台频道页 + `docs/<project>/` 各项目独立板块 |
| `docs/invoice/`、`docs/haina/` | 从旧工作文档站迁入的指南与 API 参考 |
| `docs/elecredit/`、`docs/altdatahub/` | 主仓脱敏快照 + 迁入的旧站指南/API 文档 |
| `artifacts/onefolio/config-surface.json` | OneFolio 配置面工件（由 OneFolio CI 推送，供配置覆盖校验） |
| `projects/<slug>/` | 各主仓 CI 推送的脱敏快照（**不要直接编辑**） |
| `scripts/` | 导航/API 页/CAPI 参考生成器、快照与配置覆盖校验脚本 |
| `src/`、`static/` | 站点主题、首页与静态资源 |
| `docusaurus.config.ts`、`sidebars.ts` | 站点与侧边栏配置（`sidebars.ts` 由生成器维护） |
| `HANDOFF.md` | 2026-11-18 建站交接记录（历史快照） |

## 内容来源与发布链路

```
主仓（xyj-api / altdatahub / elecredit / ocularis）docs/
  └─ CI 导出脱敏快照并推送 projects/<slug>/
OneFolio（haina）.cnb.yml
  └─ CI 推送 artifacts/onefolio/config-surface.json
CNB data-docs（内容源 + 校验 + 构建）
  └─ 单向同步到 GitHub h1s97x/data-docs
     └─ GitHub Actions 构建并发布 GitHub Pages
```

- **主仓事实源在各主仓 `docs/`**，修改快照来源文档请改主仓，不要直接编辑 `projects/` 下的快照。
- `invoice`、`haina` 等迁移文档现直接在本仓 `docs/<project>/` 维护。
- `projects/` 快照由 `scripts/check-snapshots.mjs` 校验 manifest、文件 sha256 与敏感信息残留。
- `docs/haina/onefolio/guide/configuration.md` 由 `scripts/check-config-coverage.mjs` 对照 `artifacts/onefolio/config-surface.json` 校验配置项覆盖。
- 合入 main 后，CNB 流水线（`.cnb.yml`）执行安装、生成、校验、构建，并同步到 GitHub；GitHub Actions（`.github/workflows/docs.yml`）再构建并发布 Pages。

## 本地开发

环境要求：Node.js 20+、npm（使用 `package-lock.json`）、Python 3（生成脚本需要 `pyyaml`）。

```bash
# 安装依赖
npm ci

# 启动开发服务器（默认端口 5173）
npm run dev

# 生成导航资源与 API/CAPI 参考页（需要 Python 3 + pyyaml）
python3 -m pip install pyyaml
npm run gen

# 校验快照、配置覆盖与生成结果
npm run check
python3 scripts/gen_nav_assets.py --check
python3 scripts/gen_docusaurus_api.py --check
python3 scripts/gen_capi_refs.py --check

# 构建静态站点到 build/
npm run build

# 本地预览构建产物（默认端口 4173）
npm run serve
```

站点默认使用 `baseUrl` `/data-docs/`，可通过 `DOCS_BASE_URL` 覆盖；`DOCS_EDIT_LINK` 用于配置“编辑此页”链接。
