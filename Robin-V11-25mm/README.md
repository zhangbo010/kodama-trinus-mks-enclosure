**English** · [简体中文](README.zh-CN.md) · [Project](../README.md)

# V11 · 25 mm more room behind the Robin Nano

The old cover left just 1.2 mm behind the driver heatsinks. I moved the outer face back 25 mm and added four tie points to carry two wire bundles down the inside of the cover. The chassis, both TFT35 parts, ribbon duct and side panel stay the same. **For a V10 upgrade, print one part and replace four screws with M3×30 socket head screws.**

[Single part 3MF](V11-KX-只换主板后盖.3mf?raw=true) · [Cover STL](STL/RearCover.stl) · [Cover STEP](V11-RearCover.step) · [Cover SolidCraft](V11-RearCover.sc) · [Assembly](V11-Assembly.sc) · [Routing study](V11-Routing.sc)

| Closed housing | Two wiring paths over the drivers |
| :---: | :---: |
| ![Rear assembly](V11-Rear.png) | ![Transparent routing study](V11-Routing.png) |

## Assembly

1. Disconnect power and remove the V10 cover. Keep the chassis. Replace the four M3×6 cover screws with **M3×30**. A 25 mm grip leaves 5 mm engagement. Check usable thread depth and test the empty cover first. Stop if a screw bottoms out.
2. Each bottom opening extends into the cover with a 19 mm wide notch and R3 corners. Use small ties through the four 5 × 2.6 mm tunnels. Leave enough slack to open the cover. Keep the bundles clear of edges, ribbon and fan blades. The two Ø10 mm envelopes use a 20 mm centerline bend radius. Check the actual plugs, wire diameters and bend limits.
3. The existing internal 2510 fan feeds air across the drivers toward the opposite grille and ten new rear vents. Check actual fan direction, free rotation and clearance behind the printer. The added vents have about 580 mm² of geometric open area. Airflow and operating temperature still need testing.

Housing depth from the mounting face to the outside of the cover increases from 30 to 55 mm, excluding screw heads. The nominal gap from heatsink tips to the inner panel is 26.2 mm. Tie points project 5 mm locally. The example bundles leave 10.8 mm in the depth direction over the heatsinks. TF and USB retain top access.

| Inside tie points | Exits and vents |
| :---: | :---: |
| ![Inside](V11-Inside.png) | ![Outside](V11-Cover.png) |

## Kobra X printing

The 3MF places the outer face on the bed with the cavity up. Estimates use PETG, a 0.4 mm nozzle, 0.20 mm layers, four walls, 20% gyroid, supports and brim off. Match the profile to the loaded filament. The STL keeps assembly coordinates.

| Project | Filament | Normal mode |
| --- | ---: | ---: |
| [Cover only](V11-KX-只换主板后盖.3mf?raw=true) | 67.24 g | 2 h 48 min |
| [Plate 1](V11-KX-第1盘.3mf?raw=true) bezel, rear cover, duct panel | 100.37 g | 4 h 06 min |
| [Plate 2](V11-KX-第2盘.3mf?raw=true) chassis, screen back, duct | 90.13 g | 3 h 47 min |

[Both plates](V11-KX-全套六件.3mf?raw=true) · [Six parts STEP](V11-Six.step) · [Six parts SolidCraft](V11-Six.sc) · [Other hardware and assembly steps](../Robin-V10-235mm-M3/README.md)

SolidCraft reported no static interference in the 52-body assembly or the 54-body routing study. The columns and folded ribbon meshes were checked separately. The other five solids have zero STEP Boolean difference from V10. All four projects were reloaded and each plate sliced with AnycubicSlicerNext CLI. The cover parameter `ExtraDepth` defaults to 25 mm and also rebuilt at 24 and 26 mm. Recheck screw length if changing depth. The outside column span was measured at 235 mm. Physical fit is pending.

Column geometry adapted from [Nando65’s Trinus virtual machine](https://www.thingiverse.com/thing:3129709) under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), adjusted for the measured span.
