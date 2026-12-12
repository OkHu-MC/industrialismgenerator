#!/usr/bin/env python3
"""クラフトテーブルのレシピ生成"""
import json
from pathlib import Path

MODID = "industrialismgenerator"
OUT = Path("src/main/resources/data") / MODID / "recipes"


def ig(name):
    return f"{MODID}:{name}"


def write(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def shaped(name, pattern, key, result, count=1, conditions=None):
    data = {
        "type": "minecraft:crafting_shaped",
        "pattern": pattern,
        "key": {k: {"item": v} for k, v in key.items()},
        "result": {"item": result, "count": count},
    }
    if conditions:
        data["conditions"] = conditions
    write(name, data)


# def shapeless(name, ingredients, result):
#     write(name, {
#         "type": "minecraft:crafting_shapeless",
#         "ingredients": [{"item": i} for i in ingredients],
#         "result": {"item": result},
#     })
def shapeless(name, ingredients, result, count=1, conditions=None):
    data = {
        "type": "minecraft:crafting_shapeless",
        "ingredients": [{"item": i} for i in ingredients],
        "result": {"item": result, "count": count},
    }
    if conditions:
        data["conditions"] = conditions
    write(name, data)







# "mekmm": mekmm(1.20.1)のjarに同梱されている形式
# "kubejs": KubeJSのサンプルにあった形式(chemicalInput + gas)
STYLE = "mekmm"




def enriching(name, src, dst, count=1):
    output = {"item": dst}
    if count > 1:
        output["count"] = count
    write(name, {
        "type": "mekanism:enriching",
        "input": {"amount": 1, "ingredient": {"item": src}},
        "output": output,
    })


def compressing(name, src, dst, gas="mekanism:osmium", amount=1):
    write(name, {
        "type": "mekanism:compressing",
        "chemicalInput": {"amount": amount, "gas": gas},
        "itemInput": {"amount": 1, "ingredient": {"item": src}},
        "output": {"item": dst},
    })







def main():
    # ---- 中間素材 ----
    shaped("carbon_fiber", ["CC", "CC"], {"C": "mekanism:dust_coal"}, ig("carbon_fiber"))
    shaped("carbon_mesh", ["CC"], {"C": ig("carbon_fiber")}, ig("carbon_mesh"))
    shaped("ferrospeculum_alloy_ingot", ["SSS", "BBB", "TTT"],
           {"S": "mekanism:ingot_steel", "B": "mekanism:ingot_bronze", "T": "mekanism:ingot_tin"},
           ig("ferrospeculum_alloy_ingot"))
    shaped("osmiridium_alloy", ["OCO", "CAC", "OCO"],
           {"O": ig("osmiridium_ingot"), "C": ig("ferrospeculum_alloy_plate"), "A": "minecraft:diamond"},
           ig("osmiridium_alloy"))

    # ---- 1マス太陽光発電機(originの既定レシピ。classic版は後でconfig連動) ----
    shaped("compact_solar_generator", ["CGC", "GCG", "ABA"],
           {"C": "mekanism:dust_coal", "G": "minecraft:glass",
            "A": "mekanism:basic_control_circuit",
            "B": "mekanismgenerators:advanced_solar_generator"},
           ig("compact_solar_generator"))

    # ---- 人工光 ----
    shapeless("artificial_solar_generator",
              [ig("compact_solar_generator"), "mekanism:advanced_control_circuit"],
              ig("artificial_solar_generator"))
    art = [("artificial_solar_generator", "artificial_solar_generator_x8", "mekanism:basic_induction_provider"),
           ("artificial_solar_generator_x8", "artificial_solar_generator_x64", "mekanism:advanced_induction_provider"),
           ("artificial_solar_generator_x64", "artificial_solar_generator_x512", "mekanism:elite_induction_provider")]
    for src, dst, provider in art:
        shaped(dst, ["SSS", "SPS", "SSS"], {"S": ig(src), "P": provider}, ig(dst))

    # ---- 永久光 (名前, 材料C, 前段S, 中心G) ----
    plate_c = ig("carbon_plate")
    ferro = ig("ferrospeculum_alloy_plate")
    osmir = ig("osmiridium_alloy")
    perm = [
        ("permanent_solar_generator_x2", plate_c, ig("artificial_solar_generator"), "minecraft:glowstone"),
        ("permanent_solar_generator_x8", plate_c, ig("permanent_solar_generator_x2"), "mekanism:basic_control_circuit"),
        ("permanent_solar_generator_x32", plate_c, ig("permanent_solar_generator_x8"), "mekanism:advanced_control_circuit"),
        ("permanent_solar_generator_x128", plate_c, ig("permanent_solar_generator_x32"), "mekanism:basic_induction_cell"),
        ("permanent_solar_generator_x512", plate_c, ig("permanent_solar_generator_x128"), "mekanism:advanced_induction_cell"),
        ("permanent_solar_generator_x2048", ferro, ig("permanent_solar_generator_x512"), "mekanism:elite_induction_cell"),
        ("permanent_solar_generator_x8192", ferro, ig("permanent_solar_generator_x2048"), "mekanism:ultimate_induction_cell"),
        ("permanent_solar_generator_x32768", osmir, ig("permanent_solar_generator_x8192"), "mekanism:sps_port"),
        ("permanent_solar_generator_x131072", osmir, ig("permanent_solar_generator_x32768"), "mekanism:sps_port"),
        ("permanent_solar_generator_x532480", osmir, ig("permanent_solar_generator_x131072"), ig("permanent_solar_generator_x8192")),
    ]
    for name, c, s, g in perm:
        shaped(name, ["CSC", "SGS", "CSC"], {"C": c, "S": s, "G": g}, ig(name))

    # ---- 機械レシピ ----
    enriching("carbon_plate", ig("carbon_mesh"), ig("carbon_plate"))
    enriching("ferrospeculum_alloy_plate", ig("ferrospeculum_alloy_ingot"), ig("ferrospeculum_alloy_plate"))
    compressing("osmiridium_ingot", ig("iridium_ingot"), ig("osmiridium_ingot"))
    # mekmmが無い場合の代替ルート(反物質ペレット7個)
  #  shapeless("iridium_ingot_antimatter", ["mekanism:pellet_antimatter"] * 7, ig("iridium_ingot"),
#             conditions=[{"type": "forge:not", "value": {"type": "forge:mod_loaded", "modid": "mekmm"}}])
    shaped("iridium_ingot_antimatter", ["C C", "CCC","C C"], {"C": "mekanism:pellet_antimatter"}, ig("iridium_ingot"))

    print("レシピ生成完了")


if __name__ == "__main__":
    main()
    print(OUT)