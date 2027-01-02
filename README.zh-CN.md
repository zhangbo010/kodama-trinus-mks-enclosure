[English](README.md) · **简体中文**

[![播放 42 秒中文视频：旧 3D 打印机改 CNC，120 块能改到哪一步？](docs/thumbs/trinus-cnc-v2.jpg)](https://zhangbo010.github.io/kodama-trinus-mks-enclosure/)

[▶ 在线播放](https://zhangbo010.github.io/kodama-trinus-mks-enclosure/) · [下载 MP4](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r7/Trinus-CNC-V2.mp4)　42 秒 · 中文解说与字幕 · R7 装配演示

# 我把一台全丝杆 3D 打印机重新设计成了桌面 CNC

我是 [@zhangbo010](https://github.com/zhangbo010)。这次，我给 **Kodama Trinus** 设计了一套雕刻机改装件。喷头换成了琢美的软轴雕刻头，机顶那块控制屏，则是一部旧的 **红米 2**。

我想用它刻字、刻标志、刻线稿。举个例子，**让这台机器给自己刻一块铭牌**。按我的设想，在手机上选好图案，刻刀就沿着字的轮廓走，旁边不用再摆一台电脑。

视频里提到的 **120 元**，是复用打印机、电磨、软轴和手机后，给支架耗材和紧固件预留的粗略预算。控制板、封箱和刀具还要另算。

[![R8.1 完整双机总装，左侧 Robin、右侧红米 2](docs/renders/r81-assembly.png)](docs/renders/r81-assembly.png)

**R8.1 双版总装**　双 Z 外宽按实测 **235 mm** 更新。左边蓝色顶盖是 Robin TFT35，右边橙色顶座是红米 2。两台都能看到软轴从右柱背后的琢美主机向上绕回前端手柄的完整路径。

**[下载模型和图纸](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r8.1/Trinus-235mm-R8.1-V8.zip)** · [双机同图](CNC-Dremel3000-PA6CF/R8-双Z外宽235/R8.1-双版完整软轴总装.sc?raw=true) · [红米单机](CNC-Dremel3000-PA6CF/R8-双Z外宽235/R8.1-Redmi2.sc?raw=true) · [Robin 单机](CNC-Dremel3000-PA6CF/R8-双Z外宽235/R8.1-Robin.sc?raw=true) · [安装复核](CNC-Dremel3000-PA6CF/R8-双Z外宽235/README.zh-CN.md)

**目前进度**　我已完成结构设计、数字装配和切片检查。手机界面是设计示意，实机联调和试刻还没做。

> **现阶段只适合断电、无刀试装。** [琢美 225 说明书](https://www.dremel.com/storage/en-us/225-02-211625-original%24pdf-120156-en-us.pdf)要求启动时手握手柄，并避免软轴多处弯曲。图中的固定手柄和回弯走线还需要重新设计，不能照图通电试切。清洁口只供停机后做普通清洁，请勿用家用吸尘器吸金属屑或加工粉尘。

**[看图集](docs/gallery.zh-CN.md) · [翻 18 页图纸](docs/drawings.zh-CN.md) · [下载旧版 R7](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r7/Trinus-CNC-R7.zip) · [看完整开发记录](docs/development.zh-CN.md)**

## [R9 · 软轴夹座加强与刀端环形吸尘罩](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/README.zh-CN.md)

上一版还没打印，我把两片窄压盖改成连续 37 mm 的整体压桥。刀具周围增加可拆吸口和刷圈。已完成数字试装与静力对比，限断电无刀试配。

[![R9](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/mounted.png)](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/README.zh-CN.md)

[Redmi 2](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/R9-Redmi2.sc) · [Robin](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/R9-Robin.sc) · [STEP](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/R9-Parts.step) · [3MF ①](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/R9-Clamp-Plate.3mf) · [3MF ②](CNC-Dremel3000-PA6CF/R9-加强夹座与环吸罩/R9-Shoe-Plate.3mf)

## 为什么只让雕刻头跟着滑块走？

这台打印机最值得留下的是三轴丝杆。我保留了原机架、底板和工作台，拆掉整个挤出头和挂板，给原来的滑块设计了一个夹座。上下两片压盖一起抱住琢美 225 手柄。

琢美 3000 主机比手柄重得多。我在右边立柱背后设计了一个可以 3D 打印的托座，主机从上方放进去，接头朝上。软轴从顶部绕回来，把动力传到前面的手柄。这样，滑块就不用背着整台电磨来回跑了。

| 红米 2 · 上出软轴与前端手柄 | Robin · 主板盒、TF 卡和 USB |
| :---: | :---: |
| [![红米整机](docs/renders/r81-redmi.png)](docs/renders/r81-redmi.png) | [![主板盒与偏置电磨座](docs/renders/r81-robin.png)](docs/renders/r81-robin.png) |

红米版的主机对准右立柱中心。Robin 版要给后主板盒让位，我把主机向外移了 40 mm，固定座的下端绕到板盒下面，两版都保留原底板。

| 正面 · 原来装喷头的位置 | 背面 · 右立柱上的琢美主机 |
| :---: | :---: |
| [![夹座用两片压盖固定软轴手柄](docs/thumbs/r2-7.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/软轴手柄.png) | [![主机嵌入青色打印座，接头朝上](docs/thumbs/r6-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/后视总装.png) |

## 红米 2 的背面比正面更有意思

我把红米 2 横放在两根立柱之间，正面当触摸屏，背面的电池仓留给小政 K4 控制板。这样就能省掉机身前面的小屏和背后的主板盒。

把模型翻过来一看，手机装得下，接线口却被托板挡住了。最后一版，我对着电池仓给托板开了一个 **65 × 56 mm** 的窗口，线可以从两根立柱之间穿下来。

| 从上面看 · 红米 2 和模拟界面 | 从下面看 · 留给 K4 的接线窗 |
| :---: | :---: |
| [![橙色顶座的四个压角固定横放的红米 2](docs/thumbs/r7-phone.jpg)](docs/renders/r7-phone.png) | [![从两根立柱之间看到电池仓和接头的预留空间](docs/thumbs/r7-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/两柱间接线.png) |

## 给它做一个看得见里面的箱子

我想把声音尽量留在箱子里，也想随时看清刀头。于是我用手头的 2020 铝型材设计了一套独立外框，把 5 mm 透明亚克力嵌进型材槽。前门可以整块取下，右侧橙色盖子下面留了清洁口。矮箱用来收纳，另画了一个[高罩](docs/renders/r7-high.png)看软轴需要多少空间。实际降噪效果还要测。

| 亚克力怎样卡进型材 | 橙色盖子下面的清洁口 |
| :---: | :---: |
| [![2020 型材槽口和嵌板剖面](docs/thumbs/r4-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/槽口剖面与型材下料.png) | [![可更换的箱壁清洁口和法兰](docs/thumbs/r4-port.jpg)](docs/renders/r4-port.png) |

## 硬件和软件

| 用途 | 我的选择 | 公开资料 |
| --- | --- | --- |
| 让刻刀移动 | Trinus 原机架、三轴丝杆和工作台 | [机架参考与孔位](docs/development.zh-CN.md#机架与孔位) |
| 带动刻刀 | 琢美 3000 电磨、225 软轴，夹座和主机座计划用碳纤维增强尼龙 PA6-CF 打印 | [手柄夹座](docs/files.zh-CN.md#r1) · [主机座](docs/files.zh-CN.md#r6) |
| 控制机器 | 计划由红米 2 显示坐标、发送加工指令，小政 K4 控制三轴运动 | [手机顶座与接线图](docs/files.zh-CN.md#r7) |
| 封箱和清洁 | 2020 铝型材、亚克力、可换接头，戴森快拆需另配转接头 | [板材图纸与下料清单](docs/files.zh-CN.md#r4) |
| 建模和切片 | SolidCraft 做装配，Blender 出效果图，AnycubicSlicerNext 给 Kobra X 切片 | [整机和零件文件](docs/files.zh-CN.md) |
| 检查设计 | 用 Python 估算夹座受力，比较早期软轴走线 | [计算脚本和数据](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/计算) |

手机应用和 K4 固件尚未发布。仓库里的 G-code 只用于 3D 打印外壳。

## 起点是给打印机换主板、加触摸屏

在想到用它雕刻之前，我先把 MKS Robin TFT35 嵌进两根立柱之间，给 MKS Robin Nano V1.2 做了带风道的后盒。后来做 CNC，机顶那块地方就留给了红米 2。

如果你还想继续用它打印，先看 **[Robin V8](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/main/Robin双Z外宽235-V8/README.zh-CN.md)**。这版把顶盖改到 235 mm，TF 卡和 USB 仍朝上。单柱暂按 55 mm，后板四孔还需实测。

| V8 · 触屏、后盒和卡扣 | V8 · 六件双盘 |
| :---: | :---: |
| [![V8 顶盖](docs/renders/v8-top.png)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/main/Robin双Z外宽235-V8/Robin顶盖与卡扣.png) | [![V8 摆盘](docs/renders/v8-plates.png)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/main/Robin双Z外宽235-V8/KX-六件摆盘.png) |

[只换顶盖](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/main/Robin双Z外宽235-V8/V8-KX只换顶盖.3mf?raw=true) · [第一盘](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/main/Robin双Z外宽235-V8/V8-KX第1盘.3mf?raw=true) · [第二盘](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/main/Robin双Z外宽235-V8/V8-KX第2盘.3mf?raw=true) · [六件 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/raw/main/Robin双Z外宽235-V8/V8-六件外壳.step?raw=true)

下方保留 **V7 的 225 mm 方案**，供旧版对照。

| 打印机完整装配 | 第一盘 · 顶盖、后盖、侧片 | 第二盘 · 底壳、屏托、排线槽 |
| :---: | :---: | :---: |
| [![打印机 V7 顶屏和整机](docs/thumbs/v7-7.jpg)](KX免支撑摆盘-V7/图片/V7-整机装配.png) | [![Kobra X 第一盘](docs/thumbs/v7-3.jpg)](KX免支撑摆盘-V7/图片/KX-第1盘.png) | [![Kobra X 第二盘](docs/thumbs/v7-4.jpg)](KX免支撑摆盘-V7/图片/KX-第2盘.png) |

[打印与装配说明](KX免支撑摆盘-V7/打印与装配说明.md) · [下载双盘 3MF](KX免支撑摆盘-V7/KX-V7-双盘完整工程.3mf?raw=true) · [下载六件 STEP](KX免支撑摆盘-V7/V7-六件外壳.step?raw=true)

---

**我的其他作品**　[Tenlog D3 双喷头打印机的网页控制台和离线切片器](https://github.com/zhangbo010/KaliOS-Tenlog-D3) · [传送带打印机的触摸屏与固件](https://github.com/zhangbo010/mks-tft70-belt-printui)

[聊聊你的旧机改造](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/issues) · [更多作品](https://github.com/zhangbo010?tab=repositories) · [每一版设计](docs/development.zh-CN.md#迭代快照) · [原始机架模型与署名](docs/development.zh-CN.md#资料来源与许可)
