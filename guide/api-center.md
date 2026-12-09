# API 中心

所有项目的 API 参考入口。接口定义在各 Source 仓的契约中，本站展示生成的参考页。

| 项目 | 契约形态 | API 文档 |
|---|---|---|
| ocularis | YAML Action 契约（`spec/`） | [API 概览](/projects/ocularis/docs/reference/api/index) |
| altdatahub | OpenAPI（`openapi/openapi.yaml`） | [API 文档](/reference/altdatahub/api/index) |
| elecredit | OpenAPI（`openapi/openapi.yaml`） | [API 文档](/reference/elecredit/api/index) |
| xyj-api | OpenAPI（`openapi/openapi.yaml`） | [项目文档](/projects/xyj-api/README) |

## 调用约定

- 签名：TC3-HMAC-SHA256（ocularis）或各项目自有签名
- 错误码：统一 `Response.Error.Code`
- RequestId：贯穿调用链

具体参数见各项目 API 文档；接口元数据（适用场景、限制、相关接口）见 ocularis 的接口页。
