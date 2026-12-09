#!/usr/bin/env python3
"""从 ocularis spec 生成腾讯云同款机器可读文档层（static/capi/refs/）。

结构：
  services.md                          服务索引
  service/ocularis/index.md            产品页
  service/ocularis/actions.md          接口清单
  service/ocularis/action/<Action>.md  每接口独立文档

用法：
    python3 scripts/gen_capi_refs.py
    python3 scripts/gen_capi_refs.py --check
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
# 默认指向仓库内由 ocularis 主仓快照协议推送的契约副本；--spec-root 可覆盖用于本机调试
DEFAULT_SPEC_ROOT = ROOT / "projects" / "ocularis" / "spec"
OUT = ROOT / "static" / "capi" / "refs"
HEADER = "<!-- 由 scripts/gen_capi_refs.py 从 spec/ 生成，机器可读，勿手改 -->\n\n"


def load_specs(spec_root: Path) -> list[dict[str, Any]]:
    specs = []
    for path in sorted(spec_root.glob("*/*.yaml")):
        if path.parent.name in {"common", "templates"}:
            continue
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(raw, dict) and "Action" in raw:
            specs.append(raw)
    return specs


def render_services(specs: list[dict[str, Any]]) -> str:
    lines = [HEADER, "# 业务索引\n", "服务 | 中文名 | 版本 | 简介", "--- | --- | --- | ---"]
    lines.append(
        "[ocularis](service/ocularis/index.md) | 票据查验与文档识别 | 2026-12-01 | "
        f"腾讯云 API 3.0 风格 OCR 平台，{len(specs)} 个 Action"
    )
    lines.append("[altdatahub](service/altdatahub/index.md) | 替代数据通 | - | 见 projects/altdatahub 快照")
    lines.append("[elecredit](service/elecredit/index.md) | 企业风控 | - | 见 projects/elecredit 快照")
    lines.append("[xyj-api](service/xyj-api/index.md) | 上下游发票协议 | - | 见 projects/xyj-api 快照")
    return "\n".join(lines) + "\n"


def render_index(specs: list[dict[str, Any]]) -> str:
    implemented = sum(1 for s in specs if s.get("Implemented"))
    return "\n".join([
        HEADER,
        "# 票据查验与文档识别\n",
        f"- API 版本：2026-12-01",
        f"- 接口数：{len(specs)}（已实现 {implemented}）",
        "",
        "- [接口清单](actions.md)",
        "- [最佳实践](practices.md)",
        "",
    ])


def render_actions(specs: list[dict[str, Any]]) -> str:
    lines = [HEADER, "# 票据查验与文档识别 接口清单\n", "Action | 说明 | 文档", "--- | --- | ---"]
    for s in specs:
        meta = s.get("Metadata") or {}
        desc = str(meta.get("Summary") or s.get("Description", "")).replace("\n", " ").replace("|", "\\|")
        lines.append(f"{s['Action']} | {desc} | [文档](action/{s['Action']}.md)")
    return "\n".join(lines) + "\n"


def render_action(raw: dict[str, Any]) -> str:
    action = raw["Action"]
    meta = raw.get("Metadata") or {}
    lines = [HEADER, f"# {action}\n"]
    lines.extend([f"## 接口描述\n", str(meta.get("Summary") or raw.get("Description","")), ""])
    if meta.get("Value"):
        lines.extend([f"**价值**：{meta['Value']}", ""])
    if meta.get("Scenarios"):
        lines.extend(["### 适用场景", ""] + [f"- {x}" for x in meta["Scenarios"]] + [""])
    if meta.get("Limitations"):
        lines.extend(["### 限制与前提", ""] + [f"- {x}" for x in meta["Limitations"]] + [""])

    def fields_table(title: str, fields: list[dict[str, Any]]) -> None:
        lines.extend([f"## {title}\n", "参数名 | 必选 | 类型 | 说明", "--- | --- | --- | ---"])
        for f in fields or []:
            desc = str(f.get("Description","")).replace("|", "\\|").replace("\n", " ")
            lines.append(f"{f.get('Name','')} | {'是' if f.get('Required') else '否'} | {f.get('Type','String')} | {desc}")
        lines.append("")

    fields_table("输入参数", raw.get("Input", []))
    fields_table("输出参数", raw.get("Output", []))

    example = raw.get("Example") or {}
    lines.extend(["## 示例\n", "请求：\n", "```json",
                  json.dumps(example.get("Request", {}), ensure_ascii=False, indent=2),
                  "```\n", "响应：\n", "```json",
                  json.dumps(example.get("Response", {}), ensure_ascii=False, indent=2),
                  "```\n"])
    codes = raw.get("ErrorCodes") or []
    if codes:
        lines.extend(["## 错误码\n", "错误码 | 描述", "--- | ---"])
        lines.extend(f"{c} | -" for c in codes)
        lines.append("")
    related = meta.get("RelatedActions") or []
    if related:
        lines.extend(["## 相关接口", ""])
        lines.extend(f"- [{r}](./{r}.md)" for r in related)
        lines.append("")
    return "\n".join(lines)


def build(spec_root: Path) -> dict[str, str]:
    specs = load_specs(spec_root)
    files: dict[str, str] = {
        "services.md": render_services(specs),
        "service/ocularis/index.md": render_index(specs),
        "service/ocularis/actions.md": render_actions(specs),
        "service/ocularis/practices.md": HEADER + "# 最佳实践\n\n待补充。\n",
    }
    for s in specs:
        files[f"service/ocularis/action/{s['Action']}.md"] = render_action(s)
    # 其他项目占位（快照尚未生成机器可读层）
    for slug, name in [("altdatahub", "替代数据通"), ("elecredit", "企业风控"), ("xyj-api", "上下游发票协议")]:
        files[f"service/{slug}/index.md"] = HEADER + f"# {name}\n\n当前项目文档见 [产品文档](/docs/{slug}/)。\n"
    return files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--spec-root", type=Path, default=DEFAULT_SPEC_ROOT)
    args = parser.parse_args()
    if not args.spec_root.exists():
        print(f"spec 根目录不存在: {args.spec_root}", file=sys.stderr)
        return 1
    files = build(args.spec_root)
    if args.check:
        missing = [rel for rel, content in files.items()
                   if not (OUT / rel).exists() or (OUT / rel).read_text(encoding="utf-8") != content]
        if missing:
            print(f"机器可读层与 spec 不一致 ({len(missing)}): {missing[:5]}", file=sys.stderr)
            return 1
        print(f"capi refs ok: {len(files)} files")
        return 0
    for rel, content in files.items():
        path = OUT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"generated {len(files)} machine-readable docs -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
