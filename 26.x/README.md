# Slimefun Resourcepack for Minecraft 26.2 and 26.3 (unofficial)

This folder turns the official [v1.9.0 release](https://github.com/xMikux/Slimefun-Resourcepack/releases) into a pack
that loads on Minecraft 26.2 and 26.3 and **does not need `item-models.yml` on the server**.

All textures belong to their original authors, see the credits in the main README and in `pack.mcmeta`. This folder
contains the build script, a list of item names, and in `extra/` a few textures that are not in the official release.

## What is different

- The official pack picks a texture by the `custom_model_data` number, which a server only sends after its owner installs
  `item-models.yml`. This version also looks at the Slimefun ID that every Slimefun item carries, so it works on servers
  without that file, and on renamed or translated items. Servers that do send the numbers keep working as before.
- Items that store extra data next to their ID (charge, owner) are found by their exact name instead.
- 2,366 IDs are covered. They come from Slimefun, InfinityExpansion, InfinityExpansion2, Supreme, SlimeTinker,
  Cultivation, ExtraGear, Bump, FluffyMachines, FoxyMachines, GeneticChickengineering, Gastronomicon and others.
- New textures: the seven Fluffy Barrels, the Helicopter Hat and assembled SlimeTinker tools (drawn from the head, rod
  and binder they are made of), by AlmostPanda (Pandicka), from the
  [v2.4 remake](https://www.curseforge.com/minecraft/texture-packs/slimefun-resourcepack). Matching by ID is also how
  that pack works.
- Vanilla items keep the look they have in 26.x.

## Download

Get `Slimefun-Resourcepack-26.x.zip` from the [releases of this fork](https://github.com/Arunika77/Slimefun-Resourcepack/releases) and put it in
`.minecraft/resourcepacks`.

## Build

You need Python 3.9 or newer, `Slimefun-ResourcePack.zip` and `item-models.zip` from the v1.9.0 release, and the Minecraft
26.2 client jar from `.minecraft/versions/26.2/`.

```
python build.py Slimefun-ResourcePack.zip item-models.zip 26.2.jar Slimefun-Resourcepack-26.x.zip
```

Put the resulting zip in `.minecraft/resourcepacks`. The same zip works on 26.2 and 26.3.

## Limits

- Put this pack **above** packs that change tools, such as Enchantment Glows. Both replace the same item files, and the
  game only reads the one on top, so Slimefun tools look vanilla when the other pack is higher.
- The SlimeTinker tool rules were compared with the plugin's code but not tested in game.
- An item that is renamed and also stores extra data can keep its vanilla look. This only affects base items shared by
  more than 40 Slimefun items, mostly player heads.
- 1,648 items were checked with data recorded from a local Paper server. The other IDs were not checked.
- Armor that is being worn and placed blocks do not change, only items.
