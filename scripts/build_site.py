#!/usr/bin/env python3
"""宣传站数据生成器：由 GitHub Actions 在 push / 发 Release 时调用。

读取 source/pack.json + source/mods.manifest.json，生成：
  site/mods_data.json   —— 46 个模组卡片数据（mods.html / 全局搜索使用）
  site/site_data.json   —— 整合包元数据 + 最新 Release 摘要（下载页回退数据）
"""
import json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SRC = ROOT / "source"
REPO = "benshaokkkkk/BEN_SHAO-CODE"


def classify(name: str, file: str) -> str:
    n = name + file
    if any(k in n for k in ["钠", "锂", "FerriteCore", "ModernFix", "Lithium",
                            "ImmediatelyFast", "Clumps", "实体渲染", "Sodium"]):
        return "性能优化"
    if any(k in n for k in ["JEI", "小地图", "世界地图", "苹果皮", "键位冲突", "输入法",
                            "鼠标手势", "玉", "Jade", "Cozy", "渲染机制优化", "transition"]):
        return "界面显示"
    if "FTB" in n or "ftb" in n:
        return "FTB 系列"
    if any(k in n for k in ["architectury", "cloth", "curios", "kotlin", "KotlinForForge",
                            "mezz", "Searchables", "犀牛", "Rhino", "kubejs", "KubeJS",
                            "Flywheel", "flywheel", "ponder", "Ponder", "Polymorph",
                            "配方多态", "Colorwheel", "色轮"]):
        return "前置库"
    return "机械生态"


def main():
    manifest = json.loads((SRC / "mods.manifest.json").read_text(encoding="utf-8"))
    mods = [{
        "name": m["name"],
        "file": m["file"].replace("mods/", ""),
        "src": "内置" if m["source"] == "bundled" else "Modrinth",
        "url": m.get("url") or "",
        "cat": classify(m["name"], m["file"]),
    } for m in manifest["mods"]]
    (SITE / "mods_data.json").write_text(
        json.dumps(mods, ensure_ascii=False, indent=1), encoding="utf-8")

    pack = json.loads((SRC / "pack.json").read_text(encoding="utf-8"))
    from collections import Counter
    cats = Counter(m["cat"] for m in mods)

    release = None
    try:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}/releases/latest",
            headers={"User-Agent": "site-builder/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            rel = json.load(r)
        asset = next((a for a in rel.get("assets", []) if a["name"].endswith(".mrpack")), None)
        release = {
            "tag": rel.get("tag_name"), "name": rel.get("name"),
            "date": (rel.get("published_at") or "")[:10],
            "asset": asset and asset["name"],
            "size": asset and round(asset["size"] / 1048576, 1),
            "url": asset and asset["browser_download_url"],
        }
    except Exception as e:
        print(f"⚠️ Release API 不可用（{e}），使用静态元数据")

    data = {
        "pack": {
            "name": pack.get("name"), "version": pack.get("versionId"),
            "minecraft": pack["dependencies"]["minecraft"],
            "neoforge": pack["dependencies"]["neoforge"],
            "artifact": pack.get("artifact"),
        },
        "stats": {"total": len(mods), "bundled": cats["FTB 系列"] + 0,
                  "perf": cats["性能优化"], "catalog": dict(cats)},
        "release": release,
    }
    (SITE / "site_data.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✅ 站点数据已生成：mods {len(mods)} 个；分类 {dict(cats)}")


if __name__ == "__main__":
    main()
