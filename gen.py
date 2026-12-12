#!/usr/bin/env python3
"""temp_old の旧テクスチャを、新しい命名で resources にコピーする"""
import re
import shutil
from pathlib import Path

SRC = Path("temp_old")
DST = Path("src/main/resources/assets/industrialismgenerator/textures/block")

PATTERN = re.compile(r"^(cepermanentlight|visibleray)(\d+)_(top|bottom|side)\.png$")

FACE_MAP = {
    "top": ["up"],
    "bottom": ["down"],
    "side": ["north", "south", "east", "west"],
}


def to_id(prefix, n):
    if prefix == "cepermanentlight":
        return f"permanent_solar_generator_x{n}"
    # visibleray: 1倍だけ接尾辞なし
    return "artificial_solar_generator" if n == "1" else f"artificial_solar_generator_x{n}"


def main():
    DST.mkdir(parents=True, exist_ok=True)
    copied, skipped = 0, []
    for path in sorted(SRC.glob("*.png")):
        m = PATTERN.match(path.name)
        if not m:
            skipped.append(path.name)
            continue
        bid = to_id(m.group(1), m.group(2))
        for face in FACE_MAP[m.group(3)]:
            shutil.copy2(path, DST / f"{bid}_{face}.png")
            copied += 1
    print(f"コピー完了: {copied}ファイル")
    if skipped:
        print("パターンに合わず未処理:", skipped)


if __name__ == "__main__":
    main()