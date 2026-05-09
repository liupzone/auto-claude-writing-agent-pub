#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
TARGET_DIRS = [
    ROOT / "mp-wechat/_drafts/2026-05-08-职业规划问题拆解系列",
    ROOT / "mp-wechat/_published/2026-05-08-职业规划问题拆解系列",
]


def clean_text(text: str) -> str:
    replacements = [
        ("。，", "。"),
        ("，，", "，"),
        ("??", "?"),
        ("!?", "？"),
        ("amp;", ""),
        ("C++ 和 Python 都会,如何", "C++ 和 Python 都会，如何"),
        ("，,","，"),
        ("。,", "。"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)

    text = re.sub(r"([。！？])，再加上", r"\1再加上", text)
    text = re.sub(r"([。！？])，但同时又卡在", r"\1但同时又卡在", text)
    text = re.sub(r"([。！？])，你现在至少还握着", r"\1你现在至少还握着", text)
    text = re.sub(r"([。！？])，手里已经碰过", r"\1手里已经碰过", text)
    text = re.sub(r"([。！？])，当前还得面对", r"\1当前还得面对", text)
    text = re.sub(r"([。！？])，背景里有", r"\1背景里有", text)
    text = re.sub(r"([。！？])，现在节点在", r"\1现在节点在", text)

    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def main() -> None:
    changed = 0
    for base in TARGET_DIRS:
        for path in base.iterdir():
            if not path.is_file() or not path.name.endswith(".md"):
                continue
            original = path.read_text(encoding="utf-8")
            cleaned = clean_text(original)
            if cleaned != original:
                path.write_text(cleaned, encoding="utf-8")
                changed += 1
    print(f"changed_files={changed}")


if __name__ == "__main__":
    main()
