# Slimefun Resourcepack for Minecraft 26.2 and 26.3 (unofficial)

This folder turns the official [v1.9.0 release](https://github.com/xMikux/Slimefun-Resourcepack/releases) into a pack
that loads on Minecraft 26.2 and 26.3 and **does not need `item-models.yml` on the server**.

All textures belong to their original authors, see the credits in the main README and in `pack.mcmeta`. This folder only
contains the build script and a list of item names.

## What is different

- The official pack picks a texture by the `custom_model_data` number, which a server only sends after its owner installs
  `item-models.yml`. This version also picks it by the exact item name, so it works on servers without that file. Servers
  that do send the numbers keep working as before.
- 1,640 items are matched by name. They come from Slimefun, InfinityExpansion2, Supreme, SlimeTinker, Cultivation,
  ExtraGear, Bump, FluffyMachines, FoxyMachines and GeneticChickengineering.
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

- The name must match exactly, including its color. Items renamed by the server, translated items and items renamed in an
  anvil keep their vanilla look, unless the server sends the numbers.
- The names were recorded from one server setup. Addons that were not installed there only work by number.
- Multiblock machines shown only in the guide are included when their name is known, the rest are not.
- Easter Apple Pie and Christmas Apple Pie cannot be told apart, so both use the same texture.
- Armor that is being worn and placed blocks do not change, only items.
