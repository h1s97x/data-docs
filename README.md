# data-docs

whccb 开发者体系统一文档站（Docusaurus 3），站点地址：<https://h1s97x.github.io/data-docs/>。

站点汇聚平台规范、接入指南、API 参考，以及 `xyj-api` / `altdatahub` / `elecredit` / `ocularis` 四个主仓的脱敏文档快照。

## 目录结构

| 路径 | 说明 |
|------|------|
| `docs/` | 文档站正文（产品目录、API 中心、SDK 中心、接入指南等） |
| `guide/` | 接入指南页面 |
| `reference/` | 参考文档 |
| `projects/<slug>/` | 由各主仓 CI 推送的脱敏文档快照（**不要直接编辑**） |
| `scripts/` | 导航/API 页/CAPI 参考生成器与快照校验脚本 |
| `src/`、`static/` | 站点主题、首页与静态资源 |
| `docusaurus.config.ts`、`sidebars.ts` | 站点与侧边栏配置 |
| `HANDOFF.md` | 2026-11-18 建站交接记录（历史快照，工具链已后续迁移到 Docusaurus + npm） |

## 内容来源与发布链路

```
xyj-api / altdatahub / elecredit / ocularis 主仓 docs/（唯一事实源）
  └─ 各主仓 CI 导出脱敏快照并推送 projects/<slug>/
CNB data-docs（内容源 + 校验 + 构建）
  └─ 单向同步到 GitHub h1s97x/data-docs
     └─ GitHub Actions 构建并发布 GitHub Pages
```

- **文档事实源在各主仓 `docs/`**，修改文档请改主仓，不要直接编辑 `projects/` 下的快照。
- `projects/` 快照由 `scripts/check-snapshots.mjs` 校验 manifest、文件 sha256 与敏感信息残留。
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

# 校验快照与生成结果
npm run check
python3 scripts/gen_docusaurus_api.py --check
python3 scripts/gen_capi_refs.py --check

# 构建静态站点到 build/
npm run build

# 本地预览构建产物（默认端口 4173）
npm run serve
```

站点默认使用 `baseUrl` `/data-docs/`，可通过 `DOCS_BASE_URL` 覆盖；`DOCS_EDIT_LINK` 用于配置“编辑此页”链接。
