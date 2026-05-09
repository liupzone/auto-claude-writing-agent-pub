#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SERIES_ROOTS = [
    ROOT / "mp-wechat/_drafts/2026-05-08-职业规划问题拆解系列",
    ROOT / "mp-wechat/_published/2026-05-08-职业规划问题拆解系列",
]

CATEGORY_INDEX_FILES = {
    "AI算法与数据": "01-AI算法与数据目录-final.md",
    "嵌入式与硬件": "02-嵌入式与硬件目录-final.md",
    "客户端前端与图形音视频": "03-客户端前端与图形音视频目录-final.md",
    "Java后端与云原生": "04-Java后端与云原生目录-final.md",
    "C++与系统": "05-C++与系统目录-final.md",
    "测试运维与安全": "06-测试运维与安全目录-final.md",
    "转码与非科班": "07-转码与非科班目录-final.md",
    "升学与学业决策": "08-升学与学业决策目录-final.md",
    "求职与Offer选择": "09-求职与Offer选择目录-final.md",
    "在职发展与跳槽": "10-在职发展与跳槽目录-final.md",
    "综合职业规划": "11-综合职业规划目录-final.md",
}


def load_manifest(series_root: Path) -> list[dict]:
    return json.loads((series_root / "manifest.json").read_text(encoding="utf-8"))


def category_folder_name(index_file: str) -> str:
    return index_file.replace("目录-final.md", "")


def move_primary_category_files(series_root: Path) -> dict[str, str]:
    manifest = load_manifest(series_root)
    rel_map: dict[str, str] = {}

    # create category folders and move category indexes
    for category, index_file in CATEGORY_INDEX_FILES.items():
        folder = series_root / category_folder_name(index_file)
        folder.mkdir(exist_ok=True)

        root_index = series_root / index_file
        target_index = folder / index_file
        if root_index.exists() and root_index != target_index:
            root_index.rename(target_index)

        rel_map[index_file] = f"{folder.name}/{index_file}"

    # move article files by primary category
    for item in manifest:
        category = item["primary_category"]
        index_file = CATEGORY_INDEX_FILES.get(category)
        if not index_file:
            continue
        folder = series_root / category_folder_name(index_file)
        filename = item["filename"]
        src = series_root / filename
        dst = folder / filename
        if src.exists() and src != dst:
            src.rename(dst)

        rel_path = f"{folder.name}/{filename}"
        rel_map[filename] = rel_path

        key = "draft_path" if "_drafts" in str(series_root) else "published_path"
        item[key] = str(dst)

    # write manifest back with updated paths
    (series_root / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return rel_map


def rewrite_root_links(series_root: Path, rel_map: dict[str, str]) -> None:
    # only rewrite root-level markdown files; category index files moved already keep local links valid
    for md_path in series_root.glob("*.md"):
        text = md_path.read_text(encoding="utf-8")
        updated = text
        for old_name, new_rel in rel_map.items():
            updated = updated.replace(f"]({old_name})", f"]({new_rel})")
        if updated != text:
            md_path.write_text(updated, encoding="utf-8")


def create_root_readme_note(series_root: Path) -> None:
    readme = series_root / "README.md"
    if not readme.exists():
        return
    text = readme.read_text(encoding="utf-8")
    note = "- 正文和主类别目录已按类别移动到对应子文件夹，跨类精选目录仍保留在根目录。\n"
    if note not in text:
        lines = text.splitlines()
        insert_at = 10 if len(lines) > 10 else len(lines)
        lines.insert(insert_at, note.rstrip("\n"))
        readme.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    total_roots = 0
    for series_root in SERIES_ROOTS:
        rel_map = move_primary_category_files(series_root)
        rewrite_root_links(series_root, rel_map)
        create_root_readme_note(series_root)
        total_roots += 1
    print(f"organized_roots={total_roots}")


if __name__ == "__main__":
    main()
