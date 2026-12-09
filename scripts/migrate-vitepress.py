#!/usr/bin/env python3
"""一次性迁移：VitePress Markdown → Docusaurus docs/。

- 把 projects/<product>/ 与 guide/、reference/ 的 md 迁到 docs/<product>/
- 补 Docusaurus frontmatter（id/title/slug/sidebar_position）
- 修 VitePress 无后缀内部链接 → Docusaurus 路由
- 输出 docs/MIGRATION_MAP.md 供人工核对

用法：python scripts/migrate-vitepress.py [--check]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PRODUCTS = {
    "ocularis": ROOT / "projects" / "ocularis",
    "altdatahub": ROOT / "projects" / "altdatahub",
    "elecredit": ROOT / "projects" / "elecredit",
    "xyj-api": ROOT / "projects" / "xyj-api",
}

# VitePress 旧路由 → Docusaurus 新路由（相对 docs 根，不含语言前缀）
LINK_REMAP = {
    "/projects/altdatahub/README": "/docs/altdatahub/",
    "/projects/altdatahub/docs/catalog": "/docs/altdatahub/docs/catalog",
    "/projects/altdatahub/docs/api/transport": "/docs/altdatahub/docs/api/transport",
    "/projects/altdatahub/catalog/PRODUCTS": "/docs/altdatahub/catalog/products",
    "/projects/altdatahub/service/README": "/docs/altdatahub/service/",
    "/projects/altdatahub/mcp/README": "/docs/altdatahub/mcp/",
    "/projects/altdatahub/openapi/service.yaml": "/docs/altdatahub/openapi/service.yaml",
    "/projects/ocularis/README": "/docs/ocularis/",
    "/projects/ocularis/docs/reference/api/index": "/docs/ocularis/api/",
    "/projects/elecredit/README": "/docs/elecredit/",
    "/projects/xyj-api/README": "/docs/xyj-api/",
    "/reference/altdatahub/api/index": "/docs/altdatahub/api/",
    "/reference/elecredit/api/index": "/docs/elecredit/api/",
    "/reference/elecredit/api/": "/docs/elecredit/api/",
    "/guide/project-directory": "/docs/product-directory",
    "/guide/api-center": "/docs/api-center",
    "/guide/sdk-matrix": "/docs/sdk-center",
    "/guide/architecture": "/docs/architecture",
    "/guide/release-conventions": "/docs/release-conventions",
}

FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.S)


def add_frontmatter(text: str, title: str, slug: str, position: int) -> str:
    if FRONTMATTER_RE.match(text):
        return text  # 已有 frontmatter 不覆盖
    safe_title = title.replace('"', '\\"')
    return f'---\ntitle: "{safe_title}"\nslug: {slug}\nsidebar_position: {position}\n---\n\n' + text


def remap_links(text: str) -> tuple[str, list[str]]:
    changed: list[str] = []
    def repl(match):
        raw = match.group(1)
        path = raw.split("#", 1)[0].split("?", 1)[0]
        target = LINK_REMAP.get(path)
        if target is None:
            # 未知 /xxx 路径：保留但随机后缀会断，交给 Docusaurus broken link 检查
            return match.group(0)
        suffix = raw[len(path):]
        changed.append(f"{path} -> {target}{suffix}")
        return f"]({target}{suffix})"
    return re.sub(r"\]\((/[^)]*)\)", repl, text), changed


def title_from(path: Path) -> str:
    if path.stem.upper() in {"README", "INDEX"}:
        return path.parent.name
    return path.stem.replace("-", " ").replace("_", " ")


def migrate() -> tuple[int, list[str]]:
    DOCS.mkdir(exist_ok=True)
    mapping: list[str] = []
    count = 0

    sources: list[tuple[Path, Path]] = []
    for product, base in PRODUCTS.items():
        if base.exists():
            sources.append((base, DOCS / product))
    for name, out in [("guide", DOCS), ("reference", DOCS)]:
        base = ROOT / name
        if base.exists():
            sources.append((base, out / "_legacy"))

    for src_base, dst_base in sources:
        for path in sorted(src_base.rglob("*.md")):
            rel = path.relative_to(src_base)
            dst = dst_base / rel
            if path.name.upper() in {"README.MD", "INDEX.MD"}:
                dst = dst.with_name("index.md")
            dst.parent.mkdir(parents=True, exist_ok=True)
            text = path.read_text(encoding="utf-8")
            text, changes = remap_links(text)
            slug = "/" + dst.relative_to(DOCS).with_suffix("").as_posix()
            if slug.endswith("/index"):
                slug = slug[:-6] or "/"
            text = add_frontmatter(text, title_from(path), slug, 1)
            dst.write_text(text, encoding="utf-8")
            count += 1
            mapping.append(f"{path.relative_to(ROOT)} -> {dst.relative_to(ROOT)}")
            for c in changes:
                mapping.append(f"  LINK {path.relative_to(ROOT)}: {c}")

    # 站点自有频道页
    for src, dst_name in [
        (ROOT / "index.md", "intro.md"),
    ]:
        if src.exists():
            text = src.read_text(encoding="utf-8")
            text, changes = remap_links(text)
            text = add_frontmatter(text, "首页", "/", 1)
            (DOCS / dst_name).write_text(text, encoding="utf-8")
            count += 1
            mapping.append(f"{src.relative_to(ROOT)} -> docs/{dst_name}")

    (DOCS / "MIGRATION_MAP.md").write_text(
        "# VitePress → Docusaurus 迁移映射\n\n"
        + f"共迁移 {count} 篇文档。\n\n```text\n"
        + "\n".join(mapping)
        + "\n```\n",
        encoding="utf-8",
    )
    return count, mapping


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        expected = [
            DOCS / "MIGRATION_MAP.md",
            DOCS / "ocularis" / "index.md",
            DOCS / "altdatahub" / "index.md",
            DOCS / "elecredit" / "index.md",
            DOCS / "xyj-api" / "index.md",
        ]
        missing = [str(p) for p in expected if not p.exists()]
        if missing:
            print("迁移产物缺失:\n  " + "\n  ".join(missing), file=sys.stderr)
            return 1
        print(f"migration ok: {len(list(DOCS.rglob('*.md')))} docs")
        return 0
    count, _ = migrate()
    print(f"migrated {count} markdown files into {DOCS.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
