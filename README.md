**English** · [简体中文](README.zh-CN.md)

[![Watch the 42-second Trinus conversion video in Mandarin](docs/thumbs/trinus-cnc-v2.jpg)](https://zhangbo010.github.io/kodama-trinus-mks-enclosure/)

[▶ Watch the video](https://zhangbo010.github.io/kodama-trinus-mks-enclosure/) · [Download MP4](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r7/Trinus-CNC-V2.mp4) · 42 seconds, Mandarin narration and captions · R7 CAD animation

# A second life for my Trinus 3D printer

I’m [@zhangbo010](https://github.com/zhangbo010). My old Kodama Trinus already has a worktable and three lead-screw axes. I designed a desktop CNC engraver around those parts, a Dremel 3000 and a spare Redmi 2. The first thing I’d like it to engrave is its own nameplate.

The **¥120** in the video is a rough allowance for printed mounting parts and fasteners. It assumes I can reuse the printer, rotary tool, flex shaft and phone. It leaves out the controller, enclosure and tooling.

[![Two Trinus conversions with complete flex shafts. Robin TFT35 on the left and Redmi 2 on the right.](docs/renders/r81-assembly.png)](docs/renders/r81-assembly.png)

**R8.1** · Both machines use the measured **235 mm** outside span. The blue top holds the Robin TFT35. The orange one holds the Redmi 2. Follow each shaft from the motor behind the right column to the handpiece on the carriage.

**[Get the CAD and drawings](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r8.1/Trinus-235mm-R8.1-V8.zip)** · [Both machines in SolidCraft](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235/R8.1-双版完整软轴总装.sc?raw=true) · [Redmi 2](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235/R8.1-Redmi2.sc?raw=true) · [Robin](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235/R8.1-Robin.sc?raw=true) · [Fit checks](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235)

> **CAD and unpowered fit checks only.** Remove the cutter and disconnect power. The [Dremel 225 manual](https://www.dremel.com/storage/en-us/225-02-211625-original%24pdf-120156-en-us.pdf) calls for holding the handpiece at startup and avoiding multiple bends. The fixed handpiece and return loop shown here still need redesign before powered testing. Cutting performance, including on stainless steel, has yet to be tested.

## What moves with the carriage?

I removed the entire extruder and its mounting plate in CAD. Two narrow caps hold the 225 handpiece against a printed seat on the original slider. The heavier motor stays on the frame. Its coupling points up, so you can see the whole flexible drive above the machine.

| Redmi 2 · The complete shaft | Robin · Behind the right Z column |
| :---: | :---: |
| [![Upright Dremel and complete return loop](docs/renders/r81-redmi.png)](docs/renders/r81-redmi.png) | [![Offset holder next to the rear board enclosure and upward-facing ports](docs/renders/r81-robin.png)](docs/renders/r81-robin.png) |

The Redmi motor sits on the column centerline. The Robin board box needs some of the same space, so I moved its motor 40 mm outboard and tucked the lower part of the bracket under the box. Both machines keep the original base and table.

| Two caps grip the handpiece | The original R6 drop-in motor seat |
| :---: | :---: |
| [![Two caps grip the handpiece](docs/thumbs/r2-7.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/软轴手柄.png) | [![The original R6 drop-in motor seat](docs/thumbs/r6-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/后视总装.png) |

## A phone with room for a controller

The idea is to choose a job on the phone and let a K4 board inside the battery bay control the axes. My first mount covered the connectors. A 65 × 56 mm opening now lets the wiring pass down between the two columns. The Redmi version needs no separate front display or rear controller box.

| Redmi 2 with a mock interface | Wiring access from below |
| :---: | :---: |
| [![Redmi 2 with a mock interface](docs/thumbs/r7-phone.jpg)](docs/renders/r7-phone.png) | [![Wiring access from below](docs/thumbs/r7-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/两柱间接线.png) |

The phone interface is a mock-up. The host app and K4 firmware are unpublished. The G-code in this repository is for printing parts.

## A clear enclosure made from spare extrusion

I kept the 2020 aluminum extrusion for a separate enclosure. The design uses 5 mm acrylic in nominal 6 mm slots, a removable front panel and a capped side port. The short box is for storage. The [tall cover](docs/renders/r7-high.png) shows the space the loop takes up. I have yet to measure noise reduction.

| Panel seated in a 2020 slot | Removable cleaning port |
| :---: | :---: |
| [![Panel seated in a 2020 slot](docs/thumbs/r4-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/槽口剖面与型材下料.png) | [![Removable cleaning port](docs/thumbs/r4-port.jpg)](docs/renders/r4-port.png) |

The port is reserved for ordinary cleanup with the machine off. A Dyson quick-release adapter would be a separate part. Keep metal chips and machining dust out of household vacuums.

## Parts and software

| Part of the project | What I used or plan to use | Files |
| --- | --- | --- |
| Motion | Original Trinus frame, lead screws, carriage and table | [Frame references](docs/development.md#frame) |
| Tool | Dremel 3000, 225 flex shaft, PA6-CF clamp and motor holder | [Clamp](docs/files.md#r1) · [New motor mount](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235/R8.1-Robin-Offset.step?raw=true) |
| Controls | Redmi 2 with Xiaozheng K4, or MKS Robin Nano V1.2 and TFT35 | [Controller layouts](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235) |
| Enclosure | 2020 extrusion, clear acrylic and replaceable port | [Panel drawings](docs/files.md#r4) |
| Design | SolidCraft, Blender, Python and AnycubicSlicerNext for Kobra X | [Models and calculations](docs/files.md) |

## Keeping the Trinus as a printer

All four V8 hooks broke while fitting the top. The **[V9 drop-in cover](Robin-V9-235mm)** uses two short bosses that locate in the outside notches. It lifts straight off. I kept the flush TFT35, upward-facing TF and USB ports, and the other five printed parts. If you already printed V8, only the cover changes.

| V9 · Flush TFT35 and rear housing | V9 · Right locating boss |
| :---: | :---: |
| [![Assembled cover](Robin-V9-235mm/V9-Top.png)](Robin-V9-235mm/V9-Top.png) | [![Right boss seated in the top plate](Robin-V9-235mm/V9-Fit.png)](Robin-V9-235mm/V9-Fit.png) |

**Print the 8 g gauge first.** The 235 mm outside span was measured. The notches still follow the reference model. V9 has passed CAD and slicing checks and awaits a physical fit test.

[Gauge and cover](Robin-V9-235mm/V9-KX-换盖与试配.3mf?raw=true) · [Cover only](Robin-V9-235mm/V9-KX-只换盖板.3mf?raw=true) · [Six parts on two plates](Robin-V9-235mm/V9-KX-六件双盘.3mf?raw=true) · [Editable STEP](Robin-V9-235mm/V9-Robin235.step?raw=true) · [V8 archive](Robin双Z外宽235-V8) · [V7 guide in Chinese](KX免支撑摆盘-V7/打印与装配说明.md)

## Explore the project

[Gallery](docs/gallery.md) · [Drawings](docs/drawings.md) · [All files](docs/files.md) · [Engineering notes and revisions](docs/development.md) · [Credits and licenses](docs/development.md#credits)

[Share your conversion](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/issues) · [My Tenlog D3 web console](https://github.com/zhangbo010/KaliOS-Tenlog-D3) · [My belt printer touchscreen](https://github.com/zhangbo010/mks-tft70-belt-printui) · [More of my projects](https://github.com/zhangbo010?tab=repositories)
