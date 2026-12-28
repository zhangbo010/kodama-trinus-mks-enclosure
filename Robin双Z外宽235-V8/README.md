**English** · [简体中文](README.zh-CN.md)

# MKS Robin Nano V1.2 and TFT35 · V8 for a 235 mm span

[Assembly](V8-完整装配审核.sc) · [Top in SolidCraft](V8-Robin一体顶盖235.sc) · [Top STEP](V8-Robin一体顶盖235.step) · [Six-part STEP](V8-六件外壳.step) · [Full-size check drawing](双Z柱顶外宽235-定位复核.pdf)

![Top surface, rear ports and hooks](Robin顶盖与卡扣.png)

I widened the V7 top by 5 mm at each end to match **235 mm across the outside faces**. That is the only measured dimension. With the provisional 55 mm column width, the centers are 180 mm apart and the inner gap is 125 mm. Print the A4 drawing landscape at 100% and check the 50 mm reference before using it.

## Check the fit

- The one-piece cover measures 235 × 66.98 mm and is 15.6 mm high including the clips. With X zero at the center, the screw reliefs are at ±90 mm and hook edges at ±67.5 and ±112.5 mm.
- The screen opening, standoffs, tray and ribbon path carry over from V7. Glass and cover are flush at 2.4 mm above the column tops. The 114.64 mm tray leaves a nominal 5.18 mm on each side. TF and USB face up.
- **Measure the four rear holes separately.** The new housing assumes 140 × 44 mm between centers, X ±70 mm, 27 and 71 mm down from the top. Keep an existing rear plate if it already fits and you only need the cover.
- The housing has 6.4 mm screw-head reliefs. The lower left fan post grew from 4.8 to 5.1 mm outside diameter to clear the grille edge. Its bore and location remain unchanged.

## Kobra X print layout

![Six parts on two Kobra X plates](KX-六件摆盘.png)

Trial slices used PETG, a 0.4 mm nozzle, 0.20 mm layers and supports off. Place the flat face down with the hooks up. The 260 mm bed leaves 12.5 mm at each end. The 3MFs contain geometry and orientation only.

| File | Contents | Trial slice |
| --- | --- | --- |
| [Top only](V8-KX只换顶盖.3mf) | One-piece cover | 78 layers, 28.38 g |
| [Plate 1](V8-KX第1盘.3mf) | Top, rear cover and side access panel | 80 layers, 67.26 g |
| [Plate 2](V8-KX第2盘.3mf) | Board housing, display tray and ribbon duct | 139 layers, 89.84 g |

For the full set, print plates 1 and 2 once each. I supplied separate projects because AnycubicSlicerNext 2.0.0.7 exited when reopening a combined project from the command line. The six STLs are closed. The 20 native solids passed static interference checks. Column and ribbon meshes and the four screw paths were checked separately. Leave the column reference STL off the build plate. Printing, clip fit and cooling remain untested.

Adapted from [Nando65’s Trinus virtual machine](https://www.thingiverse.com/thing:3129709) under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) with the column spacing changed. The [V7 assembly guide](../KX免支撑摆盘-V7/打印与装配说明.md) uses the earlier width.
