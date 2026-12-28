**English** · [简体中文](development.zh-CN.md) · [Project](../README.md)

# How the Trinus conversion evolved

[R8.1 CNC](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235) · [V8 printer](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/main/Robin双Z外宽235-V8) · [Download both](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r8.1/Trinus-235mm-R8.1-V8.zip) · [Gallery](gallery.md) · [Drawings](drawings.md) · [Every file](files.md)

![Both 235 mm machines with the full drive in place](renders/r81-assembly.png)

The project started with a practical question. Could I put a touchscreen between the Z posts without covering the SD slot? That made me map the top plates, the back of each column and the space behind the machine. Those same surfaces later became the phone deck and motor mount for a small engraver.

## Frame

I measured **235 mm** from the outside of the left post to the outside of the right post. In V8 and R8, each post moved out 5 mm from its old position. I moved the beam pads, fastener references and top clips with them. The base and table kept their original dimensions.

| Datum | Earlier reference | V8 and R8 family |
| --- | --- | --- |
| Outside span | 225 mm | 235 mm measured |
| Post width | 55 mm | 55 mm assumed |
| Center distance / inside gap | 170 / 115 mm | 180 / 125 mm derived |
| Clearance per side for a centered 114.64 mm tray | 0.18 mm | 5.18 mm nominal |
| Robin rear case bolt pattern | 130 × 44 mm | 140 × 44 mm assumed |
| Four carriage bolts | 45 × 45 mm | Same provisional pattern |

Community rear adapters also show a 135 × 45 mm pattern. Check the actual holes separately. The [full-size template](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235/双Z柱顶外宽235-定位复核.pdf) has a 50 mm check line. Use a [thin fit gauge](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/STL/FitGauge.stl) for the bare carriage and measure both clamp bands on your handpiece.

## The printer

The display began on the rear electronics box. Placing it between the posts made the machine shorter, but the glass, cable bend and through-slot now competed for space. The tray supports the screen from underneath. A folded ribbon runs to the rear board. The fan sits sideways inside the housing so the top can stay flat with direct access to the TF card and USB socket.

The next change joined the two column caps to the bezel. Four hooks reach below the top plates. I split the rest into a rear housing, rear cover, side panel, tray and cable duct. The [V8 plate guide](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/main/Robin双Z外宽235-V8) gives the current two-plate layout. V7 and older drawings show the previous width.

## The CNC

I removed the whole extruder assembly and retained the original X slider. The PA6-CF seat uses two caps to grip the slim 225 handpiece. That keeps the mass of the 3000 motor off the moving carriage. In the [early static calculation](files.md#r2) the idealized clamp deflected roughly 2.4–8.4 μm under a 10 N lateral load. Bearings, bit overhang, axis play, frame compliance and vibration were outside the model. Stainless steel milling remains unverified.

The first side mount had a short storage position and a tall running envelope. I then explored two control layouts, an enclosure made from 2020 extrusion and a separate 3030 frame. I kept the original Trinus structure and reserved 2020 for the acrylic enclosure. R6 replaced the tall motor support with a socket behind the right post. R7 cut an opening under the phone battery bay for the K4 harness.

R8.1 restores the visible shaft on both machines. The Robin box occupies the inner mounting row, so I moved that motor outboard by 40 mm and placed two attachment points below the box. The two [807 mm centerlines and radius samples](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235) describe geometric clearances only. The short box remains a storage concept.

> **Unplug the tool and remove the cutter for fit checks.** The [Dremel 225 manual](https://www.dremel.com/storage/en-us/225-02-211625-original%24pdf-120156-en-us.pdf) warns against multiple bends and calls for holding the handpiece at startup. The illustrated routing and fixed handpiece require redesign before powered testing.

## Revisions

| Printer | CNC |
| --- | --- |
| [V1 · Rear-mounted display](files.md#v1) | [R1 · Holder on the original carriage](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r1) |
| [V2 · A tray between the columns](files.md#v2) | [R2 · Side bracket and static-load study](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r2) |
| [V3 · Flush glass and ribbon routing](files.md#v3) | [R3 · Robin and Redmi side by side](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r3) |
| [V4 · Top access and side cooling](files.md#v4) | [R4 · The K4 battery bay and acrylic enclosure](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r4) |
| [V5 · A single cover across both posts](files.md#v5) | [R5 · Independent 3030 frame experiment](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r5) |
| [V6 · Column clips and rear mounting holes](files.md#v6) | [R6 · Rear motor socket and upward coupling](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r6) |
| [V7 · Six parts on two Kobra X plates](files.md#v7) | [R7 · Battery-bay wiring access](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r7) |
| [V8 · 235 mm top](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/main/Robin双Z外宽235-V8) | [R8 · column spacing](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r8) · [R8.1 · both return loops](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235) |

## Credits

- I adapted [Nando65’s Trinus virtual machine](https://www.thingiverse.com/thing:3129709) under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). The top and board enclosures changed. The CNC layouts replace the extruder, and the new references change post spacing and beam attachments.
- [paulliu’s spool holder](https://www.thingiverse.com/thing:2119395), [Greg_The_Maker’s adapter](https://www.thingiverse.com/thing:2179027) and [Phil Maddox’s backplate](https://www.thingiverse.com/thing:5415925) helped cross-check the mounting faces. Third-party parts retain their own [licenses](files.md#references).
- [Makerbase board drawings](https://github.com/makerbase-mks/MKS-Robin-Nano-V1.X/tree/master/hardware) · [TFT35 drawing](https://ae-pic-a1.aliexpress-media.com/kf/H42268572d61c4baf90111972038295bbj.jpg) · [Trinus manual](https://static.treatstock.com/static/uploads/printers/Trinus%20Assembly%20v1.1.pdf) · [Dremel model sources](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/README.md#原始图纸和外形边界)

The [Chinese build log](development.zh-CN.md) preserves the illustrated notes from each early iteration.
