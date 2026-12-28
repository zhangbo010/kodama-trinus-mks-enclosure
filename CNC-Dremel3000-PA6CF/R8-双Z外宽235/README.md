**English** · [简体中文](README.zh-CN.md)

# Trinus R8.1 · Two CNC layouts, one 235 mm frame

[Open both machines](R8.1-双版完整软轴总装.sc?raw=true) · [Redmi 2](R8.1-Redmi2.sc?raw=true) · [Robin](R8.1-Robin.sc?raw=true) · [Column template](双Z柱顶外宽235-定位复核.pdf)

![Robin with a blue cover and Redmi with an orange deck, both with complete drive shafts](r81-assembly.png)

Open view **01** in SolidCraft for the full assembly. The two individual files open from the rear corner, with the motor on the left of the image. The table, frame, carriage and base remain in place. The 807 mm curves connect the two modeled fittings. They show the space the flexible shaft occupies.

> **Unpowered fit checks only.** Remove the cutter and unplug the tool. The [225 manual](https://www.dremel.com/storage/en-us/225-02-211625-original%24pdf-120156-en-us.pdf) calls for holding the handpiece at startup and avoiding multiple bends. The clamps and routing shown here need redesign before powered use.

## Which motor holder?

| | Robin Nano V1.2 and TFT35 | Redmi 2 and Xiaozheng K4 |
| --- | --- | --- |
| Motor axis, mm | X 130, Y 82 | X 90, Y 82 |
| Rear holes, X and depth below column top, mm | (110, 27), (110, 93), (70, 115), (70, 137) | X 70 and 110 at depths 27 and 93 |
| Holder | [Offset SolidCraft](R8.1-Robin-Offset.sc) · [STEP](R8.1-Robin-Offset.step) | [R6 socket](../R6-Z柱背嵌式主机座/R6-一体嵌座.step) |
| Centerline and sample table | [Path](R8.1-Robin-center.csv) · [Samples](R8.1-Robin-route.csv) | [Path](软轴中心线.csv) · [Samples](回弯半径采样.csv) |
| Center radius / lowest of 285 sampled radii | 162.56 / 156.11 mm | 157.88 / 153.25 mm |

Each machine has its own X zero halfway between the columns. Positive X points to the right when viewed from the front. The pair file places the Robin origin 440 mm to the left of the Redmi origin.

![Robin controller box and offset socket](r81-robin.png)

The Robin motor sits 40 mm farther out to clear the controller. The lower web starts 4 mm below the box. The socket is editable in the comparison assembly and as a separate part. The Robin enclosure is reference geometry in the paired model. Edit it in [V8](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/main/Robin双Z外宽235-V8).

The 36 native solids passed the pair interference check. I checked the shaft endpoints, four offset holes and nearby mesh bodies separately. The motor tail and seat overlap by about 0.042 mm³ in the comparison mesh. The STEP surfaces make contact with zero intersection volume. This says nothing about the fit of a real motor or the strength of the offset bracket.

## Redmi deck and wiring

![Redmi assembly with the drive routed overhead](r81-redmi.png)

The K4 board and connections occupy the battery bay. A 65 × 56 mm opening in the deck starts 61 mm from its left end, roughly 6 mm inside the left column. Three connector envelopes clear the model. Check your plugs and cable bends by hand.

[Deck STEP](R8-只换安装板.step) · [Deck only](R8-KX只换安装板.3mf) · [Deck with four corners](R8-KX顶座五件.3mf) · [Wiring check](R8-红米2电池仓接线检查.sc) · [Opening dimensions](R8-安装板开窗定位.pdf)

The original R8 deck fits R8.1. With a Kobra X, PETG, 0.4 mm nozzle, 0.20 mm layers and supports off, the two trial slices each had 90 layers. Estimated masses were 48.73 g for the deck and 62.50 g with the four corners. These are model plates. The offset motor holder is a separate PA6-CF design.

## Measurements and earlier files

Only the **235 mm outside span** was measured. Assuming 55 mm columns gives 180 mm between centers and 125 mm inside. Each column and beam pad moved out 5 mm. The four clip edges sit at X ±67.5 and ±112.5 mm. Check the holes, clips and column widths against your machine. Print the [A4 template](双Z柱顶外宽235-定位复核.pdf) landscape at 100% and verify its 50 mm scale first.

[Original R8 view with the shaft middle hidden](R8-双版同图-外宽235.sc) · [Original Redmi assembly](R8-原机架与上出软轴.sc) · [Storage box](R8-矮箱收纳.sc) · [Tall cover](R8-高罩完整走线.sc) · [R7 wiring notes](../R7-红米电池仓接线窗/README.md)

The earlier R8 open machine, short enclosure and tall enclosure passed static checks on 29, 82 and 98 native solids, respectively. The short enclosure depicts storage. Motion, milling and the fit of the offset variant in an enclosure remain untested.

Frame adapted from [Nando65’s Trinus virtual machine](https://www.thingiverse.com/thing:3129709), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Column positions and beam pads changed. See [R6](../R6-Z柱背嵌式主机座/README.md) for motor references.
