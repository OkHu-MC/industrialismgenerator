#!/usr/bin/env python3
"""industrialismgenerator: blockstate / model / lang 生成スクリプト"""
import json
from pathlib import Path

MODID = "industrialismgenerator"
ROOT = Path("src/main/resources/assets") / MODID

# ゲーム内でF3を押してブロックを見たとき、右側に "facing" が出るなら True
HAS_FACING = True

FACES = ["up", "down", "north", "south", "east", "west"]

# (ID, 日本語名, 英語名)
VARIANTS = [
    ("compact_solar_generator", "1マス太陽光発電機", "Compact Solar Generator"),
    ("artificial_solar_generator", "人工光発電機", "Artificial Solar Generator"),
    ("artificial_solar_generator_x8", "8倍圧縮人工光発電機", "8x Compressed Artificial Solar Generator"),
    ("artificial_solar_generator_x64", "64倍圧縮人工光発電機", "64x Compressed Artificial Solar Generator"),
    ("artificial_solar_generator_x512", "512倍圧縮人工光発電機", "512x Compressed Artificial Solar Generator"),
    ("permanent_solar_generator_x2", "2倍永久光発電機", "2x Permanent Solar Generator"),
    ("permanent_solar_generator_x8", "8倍圧縮永久光発電機", "8x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x32", "32倍圧縮永久光発電機", "32x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x128", "128倍圧縮永久光発電機", "128x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x512", "512倍圧縮永久光発電機", "512x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x2048", "2048倍圧縮永久光発電機", "2048x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x8192", "8192倍圧縮永久光発電機", "8192x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x32768", "32768倍圧縮永久光発電機", "32768x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x131072", "131072倍圧縮永久光発電機", "131072x Compressed Permanent Solar Generator"),
    ("permanent_solar_generator_x532480", "532480倍圧縮永久光発電機", "532480x Compressed Permanent Solar Generator"),
]


ITEMS = [
    ("carbon_fiber", "炭素繊維", "Carbon Fiber"),
    ("carbon_mesh", "カーボンメッシュ", "Carbon Mesh"),
    ("carbon_plate", "カーボンプレート", "Carbon Plate"),
    ("ferrospeculum_alloy_ingot", "フェロ・スペキュラム合金インゴット", "Ferrospeculum Alloy Ingot"),
    ("ferrospeculum_alloy_plate", "フェロ・スペキュラム合金板", "Ferrospeculum Alloy Plate"),
    ("iridium_ingot", "イリジウムインゴット", "Iridium Ingot"),
    ("osmiridium_ingot", "オスミリジウムインゴット", "Osmiridium Ingot"),
    ("osmiridium_alloy", "オスミリジウム合金", "Osmiridium Alloy"),
]

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def blockstate(bid):
    model = f"{MODID}:block/{bid}"
    if not HAS_FACING:
        return {"multipart": [{"apply": {"model": model}}]}
    rot = {"north": 0, "east": 90, "south": 180, "west": 270}
    parts = []
    for facing, y in rot.items():
        apply = {"model": model}
        if y:
            apply["y"] = y
        parts.append({"when": {"facing": facing}, "apply": apply})
    return {"multipart": parts}


def block_model(bid):
    textures = {face: f"{MODID}:block/{bid}_{face}" for face in FACES}
    textures["particle"] = f"{MODID}:block/{bid}_up"
    return {"parent": "minecraft:block/cube", "textures": textures}


def merge_lang(path, entries):
    data = {}
    if path.exists():
        data = json.loads(path.read_text(encoding="utf-8"))
    data.update(entries)
    write_json(path, data)


def main():
    ja, en = {}, {}
    for bid, name_ja, name_en in VARIANTS:
        write_json(ROOT / "blockstates" / f"{bid}.json", blockstate(bid))
        write_json(ROOT / "models/block" / f"{bid}.json", block_model(bid))
        write_json(ROOT / "models/item" / f"{bid}.json", {"parent": f"{MODID}:block/{bid}"})
        for prefix in ("block", "container"):
            ja[f"{prefix}.{MODID}.{bid}"] = name_ja
            en[f"{prefix}.{MODID}.{bid}"] = name_en

    for iid, name_ja, name_en in ITEMS:
        write_json(ROOT / "models/item" / f"{iid}.json",
                   {"parent": "minecraft:item/generated",
                    "textures": {"layer0": f"{MODID}:item/{iid}"}})
        ja[f"item.{MODID}.{iid}"] = name_ja
        en[f"item.{MODID}.{iid}"] = name_en

    merge_lang(ROOT / "lang/ja_jp.json", ja)
    merge_lang(ROOT / "lang/en_us.json", en)

    missing = [f"{bid}_{face}.png" for bid, _, _ in VARIANTS for face in FACES
               if not (ROOT / "textures/block" / f"{bid}_{face}.png").exists()]
    print(f"生成完了。テクスチャ未配置: {len(missing)} / {len(VARIANTS) * len(FACES)}")
    for m in missing:
        print("  -", m)


if __name__ == "__main__":
    main()