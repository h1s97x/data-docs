#!/usr/bin/env python3
"""扫描 docs/ 产品目录，生成 Docusaurus sidebars.ts 与频道页。

    python3 scripts/gen_nav_assets.py            # 生成
    python3 scripts/gen_nav_assets.py --check    # 校验一致性

所有生成文件带 HEADER 标记，勿手改。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SIDEBARS = ROOT / "sidebars.ts"
HEADER = "// 由 scripts/gen_nav_assets.py 从 docs/ 生成，勿手改。\n"

PRODUCTS = [
    ("invoice", "invoice · 发票查验引擎"),
    ("haina", "haina · 海纳平台文档"),
    ("ocularis", "ocularis · 票据查验与 OCR"),
    ("altdatahub", "altdatahub · 替代数据通"),
    ("elecredit", "elecredit · 企业风控"),
    ("xyj-api", "xyj-api · 上下游发票"),
]

DIR_LABELS = {
    "api": "API 参考",
    "guide": "指南",
    "guides": "指南",
    "getting-started": "快速开始",
    "docs": "项目文档",
    "spec": "规范",
    "catalog": "产品目录",
    "contract": "数据契约",
    "mcp": "MCP",
    "openapi": "OpenAPI",
    "sdks": "SDK",
    "service": "能力服务",
    "skills": "Agent Skill",
    "reference": "参考文档",
    "references": "参考资料",
    "onefolio": "OneFolio",
    "wiki": "Wiki",
    "explanation": "架构说明",
    "common": "公共规范",
    "c": "C",
    "cpp": "C++",
    "csharp": "C#",
    "go": "Go",
    "java": "Java",
    "rust": "Rust",
    "typescript": "TypeScript",
    "python": "Python",
}

DIR_ORDER = [
    "guide",
    "guides",
    "getting-started",
    "onefolio",
    "api",
    "contract",
    "docs",
    "explanation",
    "spec",
    "catalog",
    "mcp",
    "openapi",
    "reference",
    "sdks",
    "service",
    "skills",
    "common",
]


def _frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not match:
        return {}
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return {}
    return data if isinstance(data, dict) else {}


def _doc_item(path: Path, product: str) -> dict[str, Any]:
    fm = _frontmatter(path)
    ident = path.relative_to(DOCS).with_suffix("").as_posix()
    label = fm.get("sidebar_label") or fm.get("title")
    if not label:
        if path.stem.lower() in {"readme", "index"}:
            label = product
        else:
            label = path.stem.replace("-", " ").replace("_", " ").title()
    try:
        pos = int(fm.get("sidebar_position", 1000))
    except (TypeError, ValueError):
        pos = 1000
    return {"kind": "doc", "id": ident, "label": str(label), "pos": pos,
            "is_index": path.stem.lower() in {"readme", "index"}}


def _children(dir_path: Path, product: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for entry in sorted(dir_path.iterdir()):
        if entry.is_dir():
            sub = _children(entry, product)
            if not sub:
                continue
            order = DIR_ORDER.index(entry.name) if entry.name in DIR_ORDER else len(DIR_ORDER)
            first_pos = min((x.get("pos", 1000) for x in sub if x["kind"] == "doc"), default=1000)
            items.append({
                "kind": "category",
                "name": entry.name,
                "label": DIR_LABELS.get(entry.name, entry.name),
                "items": sub,
                "pos": first_pos,
                "order": order,
            })
        elif entry.suffix == ".md" and entry.name != "MIGRATION_MAP.md":
            items.append(_doc_item(entry, product))

    docs = sorted(
        [x for x in items if x["kind"] == "doc"],
        key=lambda x: (0 if x["is_index"] else 1, x["pos"], x["label"]),
    )
    cats = sorted(
        [x for x in items if x["kind"] == "category"],
        key=lambda x: (x["order"], x["name"]),
    )
    return docs + cats


def _quote(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def _render_items(items: list[dict[str, Any]], indent: int) -> list[str]:
    pad = " " * indent
    lines: list[str] = []
    for item in items:
        if item["kind"] == "doc":
            lines.append(
                f"{pad}{{type: 'doc', id: {_quote(item['id'])}, label: {_quote(item['label'])}}},\n"
            )
        else:
            lines.append(f"{pad}{{\n")
            lines.append(f"{pad}  type: 'category',\n")
            lines.append(f"{pad}  label: {_quote(item['label'])},\n")
            lines.append(f"{pad}  collapsed: true,\n")
            lines.append(f"{pad}  items: [\n")
            lines.extend(_render_items(item["items"], indent + 4))
            lines.append(f"{pad}  ],\n")
            lines.append(f"{pad}}},\n")
    return lines


def render_sidebars() -> str:
    chunks = [HEADER, "import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';\n\n",
              "const sidebars: SidebarsConfig = {\n"]
    # 平台频道树
    chunks.append("  platform: [\n")
    for ident, title in [
        ("intro", "首页"),
        ("product-directory", "项目目录"),
        ("api-center", "API 中心"),
        ("sdk-center", "SDK 中心"),
        ("architecture", "契约驱动架构"),
        ("release-conventions", "发版约定"),
    ]:
        chunks.append(f"    {{type: 'doc', id: '{ident}', label: '{title}'}},\n")
    chunks.append("  ],\n")

    for product, _label in PRODUCTS:
        base = DOCS / product
        if not base.exists():
            continue
        items = _children(base, product)
        if not items:
            continue
        chunks.append(f"  {_quote(product)}: [\n")
        chunks.extend(_render_items(items, 4))
        chunks.append("  ],\n")
    chunks.append("};\n\nexport default sidebars;\n")
    return "".join(chunks)


def ensure_channel_pages() -> None:
    """确保频道页存在（幂等；已存在则不覆盖）。"""
    pages = {
        "product-directory.md": ("项目目录", "# 项目目录\n\n查看 whccb 体系下全部项目与入口。\n\n"
                                 "- [invoice · 发票查验引擎](/docs/invoice)\n"
                                 "- [haina · 海纳平台文档](/docs/haina)\n"
                                 "- [elecredit · 企业风控](/docs/elecredit)\n"
                                 "- [altdatahub · 替代数据通](/docs/altdatahub)\n"
                                 "- [ocularis · 票据查验与 OCR](/docs/ocularis)\n"
                                 "- [xyj-api · 上下游发票](/docs/xyj-api)\n"),
        "api-center.md": ("API 中心", "# API 中心\n\n各项目 API 参考入口。\n\n"
                          "- [invoice API](/docs/invoice/api/verify)\n"
                          "- [haina OneFolio API](/docs/haina/onefolio/api)\n"
                          "- [altdatahub API](/docs/altdatahub/api)\n"
                          "- [elecredit API](/docs/elecredit/api)\n"
                          "- [ocularis 能力参考](/docs/ocularis/docs/reference/capabilities)\n"
                          "- [xyj-api 协议](/docs/xyj-api/docs/protocol)\n"),
        "sdk-center.md": ("SDK 中心", "# SDK 中心\n\n多语言 SDK 矩阵与发版约定。\n\n"
                          "- [invoice 客户端 SDK](/docs/invoice/guide/client-sdk)\n"
                          "- [altdatahub SDK 指南](/docs/altdatahub/guides/sdks)\n"
                          "- [elecredit Python SDK](/docs/elecredit/guide/python-sdk)\n"
                          "- [xyj-api SDK 矩阵](/docs/xyj-api/sdks)\n"
                          "- [发版约定](/docs/release-conventions)\n"),
    }
    for name, (title, body) in pages.items():
        path = DOCS / name
        if not path.exists():
            path.write_text(f'---\ntitle: "{title}"\nslug: /{path.stem}\nsidebar_position: 1\n---\n\n' + body, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    content = render_sidebars()
    if args.check:
        if not SIDEBARS.exists() or SIDEBARS.read_text(encoding="utf-8") != content:
            print("sidebars.ts 与 docs/ 不一致，请运行 gen_nav_assets.py", file=sys.stderr)
            return 1
        print(f"nav assets ok: {len(list(DOCS.rglob('*.md')))} docs")
        return 0
    ensure_channel_pages()
    SIDEBARS.write_text(content, encoding="utf-8")
    print(f"generated sidebars.ts ({len(PRODUCTS)} products)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
