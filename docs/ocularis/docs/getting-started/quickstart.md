---
title: "quickstart"
slug: /ocularis/docs/getting-started/quickstart
sidebar_position: 1
---

# 5 分钟快速开始

## 1. 启动服务

```bash
export OCULARIS_CREDENTIALS="secret-id:secret-key"
uvicorn ocularis.main:app --host 127.0.0.1 --port 8003
```

## 2. 检查健康与能力

```bash
curl http://127.0.0.1:8003/health
curl http://127.0.0.1:8003/capabilities
```

`/capabilities` 返回 69 个 Action 的实现状态、频控、验证码求解器与核验来源。

## 3. 用 CLI 调一次 OCR

```bash
ocularis config init --profile uat --endpoint http://127.0.0.1:8003
ocularis auth add --profile uat
ocularis --profile uat --format json +ocr --image /path/to/image.png
```

成功输出以 `ok: true` 开头，失败输出在 stderr，退出码非 0。

## 4. 用 Python SDK 调一次 OCR

```python
from ocularis_sdk.common.credential import Credential
from ocularis_sdk.common.profile import ClientProfile, HttpProfile
from ocularis_sdk.ocularis.v20261201 import OcularisClient

client = OcularisClient(
    Credential("secret-id", "secret-key"),
    profile=ClientProfile(http_profile=HttpProfile(endpoint="127.0.0.1", scheme="http")),
)
print(client.call("GeneralAccurateOCR", {"ImageBase64": "..."}))
```
