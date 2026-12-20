"""Build a Minecraft 26.2 / 26.3 version of the Slimefun Resourcepack that does not need item-models.yml.

The official release picks a texture by the custom_model_data number the server sends. Minecraft 1.21.5+ can also
pick a model by the exact item name, so this script adds the names (names.json) as a second rule:

    number from item-models.yml  ->  item name  ->  vanilla look

    python build.py <Slimefun-ResourcePack.zip> <item-models.zip> <Minecraft 26.2 client jar> <output.zip>

The two zips are the files of the official release, the jar is .minecraft/versions/26.2/26.2.jar.
"""
import collections
import json
import re
import sys
import zipfile
from pathlib import Path

release, models_zip, client, output = map(Path, sys.argv[1:5])
OVERLAY = "ia_overlay_1_21_6_plus/"
ITEMS = "assets/minecraft/items/"
NAMES = json.loads((Path(__file__).parent / "names.json").read_text(encoding="utf8"))


def dump(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


with zipfile.ZipFile(models_zip) as z:
    ids = {m[1]: int(m[2]) for m in
           re.finditer(r"(?m)^([A-Za-z0-9_\-]+):\s*(\d+)\s*$", z.read("item-models.yml").decode("utf8"))}

with zipfile.ZipFile(client) as jar:
    vanilla_files = set(jar.namelist())

files = {}
packs = {}
with zipfile.ZipFile(release) as z:
    for n in z.namelist():
        if n.endswith("/"):
            continue
        if n.startswith(OVERLAY + ITEMS):
            packs[Path(n).stem] = json.loads(z.read(n))
        # models/item holds the old "overrides" format, which 26.x ignores. Keep only the ones the game no longer
        # ships (item/prismarine and other blocks), because some models still point at them.
        elif not n.startswith("ia_overlay_") and not (
                n.startswith("assets/minecraft/models/item/") and n in vanilla_files):
            files[n] = z.read(n)

entries = {base: {int(e["threshold"]): e["model"] for e in d["model"]["entries"]} for base, d in packs.items()}
by_number = {}
for base, rows in entries.items():
    for number, model in rows.items():
        by_number.setdefault(number, []).append((base, model))

cases = collections.defaultdict(lambda: collections.defaultdict(list))  # base item -> exact name -> [(lore, model)]
check = []
skipped, shared = [], []
for item, seen in NAMES.items():
    found = by_number.get(ids.get(item, 0))
    if not found:
        skipped.append(item)
        continue
    for row in seen:
        base = row["base"].removeprefix("minecraft:")
        model = next((m for b, m in found if b == base), found[0][1])
        key = json.dumps(row["name"], sort_keys=True)
        lore = row.get("lore")
        if any(old == lore or model == m for old, m in cases[base][key]):
            if all(model != m for _, m in cases[base][key]):
                shared.append(item)
            continue
        if cases[base][key] and not lore:
            shared.append(item)
            continue
        cases[base][key].append((lore, model))
        check.append({**({"lore": lore} if lore else {}), "id": item, "base": base, "name": row["name"], "number": ids[item],
                      "numberBase": base if any(b == base for b, _ in found) else found[0][0]})


def by_lore(rows):
    """Items with the same name (Mob Data Cards, fertilizers) differ only in their lore."""
    if len(rows) == 1:
        return rows[0][1]
    return {"type": "minecraft:select", "property": "minecraft:component", "component": "minecraft:lore",
            "fallback": rows[0][1], "cases": [{"when": lore, "model": m} for lore, m in rows if lore]}


with zipfile.ZipFile(client) as jar:
    for base in sorted(set(entries) | set(cases)):
        vanilla = json.loads(jar.read(f"{ITEMS}{base}.json"))
        model = vanilla["model"]
        if cases[base]:
            model = {"type": "minecraft:select", "property": "minecraft:component",
                     "component": "minecraft:custom_name", "fallback": model,
                     "cases": [{"when": json.loads(k), "model": by_lore(rows)} for k, rows in cases[base].items()]}
        if base in entries:
            model = {"type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0,
                     "fallback": model,
                     "entries": [{"threshold": n, "model": m} for n, m in sorted(entries[base].items())]}
        files[f"{ITEMS}{base}.json"] = dump({**packs.get(base, {}), **vanilla, "model": model}).encode("utf8")

# a few block models have no particle texture, which the game reports as missing
fixed = 0
for n, data in files.items():
    if re.match(r"assets/(?!minecraft/)[^/]+/models/.*\.json$", n):
        model = json.loads(data)
        textures = model.get("textures", {})
        cube = "elements" in model or model.get("parent", "").removeprefix("minecraft:") == "block/cube"
        if cube and textures and "particle" not in textures:
            textures["particle"] = next(iter(textures.values()))
            files[n] = dump(model).encode("utf8")
            fixed += 1

meta = json.loads(files["pack.mcmeta"])
release_name = re.search(r"v[\d.]+", json.dumps(meta["pack"]["description"]))[0]
files["pack.mcmeta"] = dump({"pack": {
    "description": ["§2Slimefun §9Resourcepack §6Remake", f"\n§b{release_name} §ffor 26.2 - 26.3 (unofficial)"],
    "min_format": [84, 0], "max_format": [99, 0], "Credits": meta["pack"].get("Credits", {})}}).encode("utf8")

with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n in sorted(files):
        z.writestr(zipfile.ZipInfo(n, (2025, 1, 1, 0, 0, 0)), files[n], zipfile.ZIP_DEFLATED, 9)
output.with_suffix(".check.json").write_text(dump(check), encoding="utf8")
print(f"{len({c['id'] for c in check})} items by name, {sum(map(len, entries.values()))} by number, "
      f"{len(set(entries) | set(cases))} base items, {fixed} particle textures filled in")
print("no texture in the pack:", len(skipped), skipped[:10])
print("same name and lore as another item, first one wins:", len(shared), shared)
