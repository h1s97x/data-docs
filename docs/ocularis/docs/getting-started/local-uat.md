---
title: "local uat"
slug: /ocularis/docs/getting-started/local-uat
sidebar_position: 1
---

# 本地 UAT

## 启动

```bash
export OCULARIS_CREDENTIALS="uat:uat-secret"
uvicorn ocularis.main:app --host 127.0.0.1 --port 8003
```

## 无鉴权端点

```bash
curl http://127.0.0.1:8003/health
curl http://127.0.0.1:8003/capabilities
```

## 带签名调用

项目内辅助脚本：

```bash
python tools/uat_call.py GeneralAccurateOCR --image /tmp/ocularis-uat.png
python tools/uat_call.py DescribeTableOCRJob --body '{"JobId":"uat-probe"}'
```

CLI：

```bash
OCULARIS_SECRET_ID=uat OCULARIS_SECRET_KEY=uat-secret \
  ocularis --profile uat --format json +ocr --image /tmp/ocularis-uat.png
```

## 已知限制

- 文档智能 Action 未配置 VLM 时返回 `FailedOperation.UnOpenError`。
- 核验类 Action 需要外部权威数据源或税局站点可达。
- 未实现的 Action 统一返回 `FailedOperation.UnOpenError`。
