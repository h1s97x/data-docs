#!/usr/bin/env python3
"""扫描 docs/ 产品目录，生成 Docusaurus sidebars.ts 与频道页。

    python3 scripts/gen_nav_assets.py            # 生成
    python3 scripts/gen_nav_assets.py --check    # 校验一致性

所有生成文件带 HEADER 标记，勿手改。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SIDEBARS = ROOT / "sidebars.ts"
HEADER = "// 由 scripts/gen_nav_assets.py 从 docs/ 生成，勿手改。\n"

PRODUCTS = [
    ("ocularis", "ocularis · 票据查验与 OCR"),
    ("altdatahub", "altdatahub · 替代数据通"),
    ("elecredit", "elecredit · 企业风控"),
    ("xyj-api", "xyj-api · 上下游发票"),
]


def _docs_of(product: str) -> list[tuple[str, str]]:
    base = DOCS / product
    if not base.exists():
        return []
    result = []
    for path in sorted(base.rglob("*.md")):
        if path.name == "MIGRATION_MAP.md":
            continue
        ident = path.relative_to(DOCS).with_suffix("").as_posix()
        title = path.stem.replace("-", " ").replace("_", " ").title()
        if path.stem.lower() in {"readme", "index"}:
            title = product
        result.append((ident, title))
    return result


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

    for product, label in PRODUCTS:
        docs = _docs_of(product)
        if not docs:
            continue
        chunks.append(f"  '{product}': [\n")
        for ident, title in docs:
            safe = title.replace("'", "\\'")
            chunks.append(f"    {{type: 'doc', id: '{ident}', label: '{safe}'}},\n")
        chunks.append("  ],\n")
    chunks.append("};\n\nexport default sidebars;\n")
    return "".join(chunks)


def ensure_channel_pages() -> None:
    """确保频道页存在（幂等；已存在则不覆盖）。"""
    pages = {
        "product-directory.md": ("项目目录", "# 项目目录\n\n查看 whccb 体系下全部项目与入口。\n\n- [ocularis](./ocularis/)\n- [altdatahub](./altdatahub/)\n- [elecredit](./elecredit/)\n- [xyj-api](./xyj-api/)\n"),
        "api-center.md": ("API 中心", "# API 中心\n\n各项目 API 参考入口。\n\n- [ocularis API](./ocularis/api/)\n- [altdatahub API](./altdatahub/api/)\n- [elecredit API](./elecredit/api/)\n"),
        "sdk-center.md": ("SDK 中心", "# SDK 中心\n\n多语言 SDK 矩阵与发版约定。\n\n- [发版约定](./release-conventions)\n"),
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
