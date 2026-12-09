#!/usr/bin/env python3
"""从 ocularis spec 生成 Docusaurus 格式的 Action 接口页。

输入：/workspace/spec/*/*.yaml（通过 --spec-root 覆盖）
输出：docs/ocularis/api/<Action>.md

用法：
    python3 scripts/gen_docusaurus_api.py
    python3 scripts/gen_docusaurus_api.py --check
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
OUT = ROOT / "docs" / "ocularis" / "api"
HEADER = "<!-- 由 scripts/gen_docusaurus_api.py 从 spec/ 生成，勿手改 -->\n\n"


def load_specs(spec_root: Path) -> list[dict[str, Any]]:
    specs = []
    for path in sorted(spec_root.glob("*/*.yaml")):
        if path.parent.name in {"common", "templates"}:
            continue
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(raw, dict) and "Action" in raw:
            specs.append(raw)
    return specs


def md_safe(text: Any) -> str:
    """转义 MDX 会误判为 JSX 的尖括号与表格竖线。"""
    return str(text or "").replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")


def table(fields: list[dict[str, Any]]) -> list[str]:
    lines = ["| 参数名 | 必选 | 类型 | 说明 |", "|---|---|---|---|"]
    for f in fields or []:
        required = "是" if f.get("Required") else "否"
        desc = md_safe(f.get("Description", ""))
        type_ = md_safe(f.get("Type", "String"))
        lines.append(f"| {f.get('Name','')} | {required} | {type_} | {desc} |")
    return lines


def render_action(raw: dict[str, Any]) -> str:
    action = raw["Action"]
    meta = raw.get("Metadata") or {}
    lines = [
        f"---\ntitle: \"{action}\"\nslug: /ocularis/api/{action}\nsidebar_position: 1\n---\n",
        HEADER,
        "import DebugButton from '@site/src/components/DebugButton';\n",
        f"# {action}\n",
        f"> {md_safe(meta.get('Summary') or raw.get('Description',''))}\n",
    ]
    if raw.get("Implemented"):
        lines.append('<DebugButton action="' + action + '" />\n')
    lines.extend([
        "## 接口描述\n",
        f"- Action：`{action}`",
        f"- 分类：{raw.get('Category','ocr')} · Tier {raw.get('Tier','A')}",
        f"- 状态：{'已实现' if raw.get('Implemented') else '未开通'}",
        f"- 频率限制：{raw.get('FrequencyLimit',20)} 次/秒",
        "",
    ])
    if meta.get("Audience"):
        lines.extend(["**目标读者**：" + "、".join(str(x) for x in meta["Audience"]), ""])
    if meta.get("Value"):
        lines.extend(["**价值**：" + md_safe(meta["Value"]), ""])
    if meta.get("Scenarios"):
        lines.extend(["### 适用场景", ""] + [f"- {md_safe(x)}" for x in meta["Scenarios"]] + [""])
    if meta.get("Limitations"):
        lines.extend(["### 限制与前提", ""] + [f"- {md_safe(x)}" for x in meta["Limitations"]] + [""])

    lines.extend(["## 输入参数\n", *table(raw.get("Input", [])), ""])
    lines.extend(["## 输出参数\n", *table(raw.get("Output", [])), ""])
    for name, fields in (raw.get("Structures") or {}).items():
        lines.extend([f"### {name}\n", *table(fields), ""])

    example = raw.get("Example") or {}
    lines.extend([
        "## 示例\n",
        "请求：\n",
        "```json",
        json.dumps(example.get("Request", {}), ensure_ascii=False, indent=2),
        "```\n",
        "响应（Response 内部）：\n",
        "```json",
        json.dumps(example.get("Response", {}), ensure_ascii=False, indent=2),
        "```\n",
    ])
    codes = raw.get("ErrorCodes") or []
    if codes:
        lines.extend(["## 错误码\n", "| 错误码 |", "|---|"])
        lines.extend(f"| `{c}` |" for c in codes)
        lines.append("")

    related = meta.get("RelatedActions") or []
    if related:
        lines.extend(["## 相关接口", ""])
        lines.extend(f"- [{r}](./{r}.md)" for r in related)
        lines.append("")
    return "\n".join(lines)


def build(spec_root: Path) -> dict[str, str]:
    return {f"{raw['Action']}.md": render_action(raw) for raw in load_specs(spec_root)}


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
        missing = [name for name, content in files.items()
                   if not (OUT / name).exists() or (OUT / name).read_text(encoding="utf-8") != content]
        if missing:
            print(f"API 页与 spec 不一致 ({len(missing)}): {missing[:5]}", file=sys.stderr)
            return 1
        print(f"api pages ok: {len(files)} actions")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"generated {len(files)} API pages -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
