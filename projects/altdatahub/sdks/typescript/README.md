# altdatahub（TypeScript）

封装中国人民银行征信中心「**金融信用信息基础数据库替代数据通**」产品的第三方 TypeScript SDK
（**非官方**，与征信中心无隶属关系）。

- **运行时仅依赖共享基座**：`@h1s97x/data-sdk@0.1.0`（另用 `fetch`（Node 18+ 内置）+ `node:test`，开发依赖只有 `typescript`、`@types/node`）；
- **类型是生成的**：`src/types.ts`（2700 行、51 个产品接口 + 12 个子结构）由 `tools/gen_code.py`
  从 `catalog/products.json` 产出，`gen_code.py --check` 在 CI 里守着；
- **全程 `Promise`**：与 Python 版的唯一签名差异，因为 `fetch` 是异步的。
- **共享基座**：运行时依赖 `@h1s97x/data-sdk@0.1.0`（CNB npm 制品库发布版，精确版本锁死；
  `.npmrc` 将 `@h1s97x` scope 指向 `https://npm.cnb.cool/h1s97x/npm/-/packages/`），
  超时常量与 `Retry-After` 解析委托 toolkit 共享实现，`npm run check:toolkit` 在 CI 防版本漂移。

## 安装与构建

消费方安装（包名 `@h1s97x/altdatahub`，私有源与公开源均可）：

```bash
npm install @h1s97x/altdatahub
```

**内网场景**：不要改全局 `registry`，只在项目级 `.npmrc` 配 scope 级映射：

```ini
@h1s97x:registry=https://npm.cnb.cool/h1s97x/npm/-/packages/
//npm.cnb.cool/h1s97x/npm/-/packages/:_authToken=${CNB_TOKEN}
```

公开源 `https://registry.npmjs.org/` 不需要额外配置（scoped 包已声明 `access: public`）。

本仓库开发：

```bash
cd sdks/typescript
npm ci
npm run build      # tsc → dist/
npm test           # build + node --test dist/tests/*.test.js
```

## 发布

发布只走 CNB 流水线，tag 带包前缀，版本必须与 `package.json` 一致：

| tag | 目标 | 凭据 |
|---|---|---|
| `cli-v<version>` | CNB npm + npmjs.org（TS CLI） | 内置 `${CNB_TOKEN}` / `NPMJS_TOKEN` |

tag 必须打在包含发布配置的 `main` 提交上（CNB 按 tag 所指提交读取 `.cnb.yml`）。
两个 job 都会先校验版本、再 `npm view` 做幂等跳过，发布完成后从对应制品库安装并跑一次离线查询（`npm run smoke:published`）。

## 用法

```ts
import { HubClient, PRODUCT_CODES, type S0101BasicProfile } from '@h1s97x/altdatahub';

// 离线（把上游响应喂进模型层，不发网络请求）
const offline = new HubClient(
  new MappingTransport({ S0101: { data: [{ entType: '有限责任公司' }] } }),
);
const rows = await offline.enterpriseBasic[S0101BasicProfile](PRODUCT_CODES.S0101, {
  entName: '贵州茅台',
});
rows[0]?.entType; // '有限责任公司'
rows[0]?.raw;     // 原始对象，分册未覆盖的新字段不会丢

// 真实调用：从 EDS_* 环境变量取网关参数
const client = HubClient.fromEnv();
await client.enterpriseBasic(PRODUCT_CODES.S0101, {
  entName: '贵州茅台',
  page: '1',
  pageSize: '20',
});
```

## 公共参数（环境变量）

缺任何一个都会在**本地**报错并列出变量名，不回显取值。

| 环境变量 | 说明 |
|---|---|
| `EDS_BASE_URL` | 网关地址 |
| `EDS_ACCOUNT` | 授权字串（凭据） |
| `EDS_OPERATE_USER_ID` / `EDS_OPERATE_USER_NAME` | 用户编号 / 查询用户名 |
| `EDS_SCENE` | 来源系统简称（大写英文字母） |
| `EDS_ORG_ID` / `EDS_ORG_ID_NAME` | 查询机构编号 / 机构名 |
| `EDS_VALID_DAY` | 选填，数据有效期（0=每次查最新），默认 0 |
| `EDS_TIMEOUT` | 选填，**秒**（内部换算成毫秒），默认 15（连接超时由 Node fetch/undici 默认 10s） |
| `EDS_SERVICE_CODE_PATTERN` | 选填，服务号模板，默认 `izxzx{product_code}` |

## 与 Python 版的对应关系

| Python | TypeScript |
|---|---|
| `client.enterprise_basic(code, entName="x")` | `client.enterpriseBasic(code, { entName: 'x' })` |
| `client.from_env()` | `HubClient.fromEnv()` |
| `EdsConfig(...)` 的 `org_id` | `EdsConfig` 的 `orgId`（camelCase） |
| `list[Record]` | `Promise<AnyRecord[]>`，可标注泛型 |
| `EdsBizError.retryable` | 同名同义 |

错误分类、重试语义、错误码判定、「先判错再取数据行」的链路顺序与 Python 版逐条一致 ——
那边的 4 个业务码（1000/2000/3000/9999）与可重试性在这里用同一张表。

## 契约口径与已知边界

- 响应信封（`data[].data`）与错误码字段名（`code` / `msg`）已由真实响应确认；
  服务号模板 `izxzx{product_code}` 已全量验证（官方清单与 `eds_validday` 类型原文仍待确认，
  详见 [`docs/api/transport.md`](../../docs/api/transport.md)）。
- 8 个 `eds_*` 公共参数由 `EdsConfig` 强类型承载；常用业务参数（`entName` / `idNum` /
  `idType` / `queryReason` / `page` / `pageSize` / `productParameter`）在本地校验，
  S0206 / S1201 必传 `productParameter`；其余产品参数保持平铺透传。
- 传输层不自动重试：失败抛带 `retryable` / `retryAfter` 的 `TransportError`；
  统一超时口径为连接 10s（Node fetch/undici 默认）、普通请求 15s、长耗时 60s。
