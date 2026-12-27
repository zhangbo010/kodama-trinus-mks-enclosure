# Kodama Trinus / 磐纹 F1 · V7 顶屏与主板盒

MKS Robin TFT35 嵌在两根 Z 立柱之间，触摸面与一体顶盖齐平。后置的 MKS Robin Nano V1.2 主板盒从顶部插拔 TF 卡和 USB，内置 2510 风扇横向吹过驱动散热片。

[打印与装配指南](KX免支撑摆盘-V7/打印与装配说明.md)　·　[下载 Kobra X 双盘 3MF](KX免支撑摆盘-V7/KX-V7-双盘完整工程.3mf?raw=true)　·　[六件 STEP](KX免支撑摆盘-V7/V7-六件外壳.step?raw=true)　·　[分件 STL](KX免支撑摆盘-V7/STL)

另有 [琢美 3000 软轴 CNC 支线](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc/dremel-3000-flex)，包含替换挤出总成的 PA6‑CF 滑块直装夹座、试配片和独立摆盘，当前供断电试装。

## V7 完整装配

| 整机前上方 · 柱顶嵌屏 | 后上方 · 合盖与插口 |
| :---: | :---: |
| [![整机前上方，橙色顶盖横跨双 Z 立柱，X 横梁位于屏幕前方](KX免支撑摆盘-V7/图片/V7-整机装配.png)](KX免支撑摆盘-V7/图片/V7-整机装配.png) | [![主板盒合盖后，顶部可见 TF 卡槽和 USB 口，侧面可见散热格栅](KX免支撑摆盘-V7/图片/V7-后上方合盖.png)](KX免支撑摆盘-V7/图片/V7-后上方合盖.png) |

以上是 V7 数模装配效果图，颜色用于区分结构。**实物尚待试印和试装。** V7 按两柱净宽 115 mm、背面四孔中心距 130 × 44 mm 建模。Phil Maddox 的 R2、R3 后板孔距均为 135 × 45 mm，实机若符合这组尺寸，请先改底壳孔位再打印。屏幕托盘宽 114.64 mm，居中时每侧仅余 0.18 mm。[R2、R3 和风扇支架](图纸资料/Thingiverse-柱顶基准/5415925)

## Kobra X 双盘摆放

| 第 1 盘 · 顶盖、后盖、检修侧片 | 第 2 盘 · 底壳、屏幕托盘、排线槽 |
| :---: | :---: |
| [![第 1 盘，前方顶盖外观面朝下，后方是后盖与侧片](KX免支撑摆盘-V7/图片/KX-第1盘.png)](KX免支撑摆盘-V7/图片/KX-第1盘.png) | [![第 2 盘，前方底壳开口向上，后方是托盘和排线槽](KX免支撑摆盘-V7/图片/KX-第2盘.png)](KX免支撑摆盘-V7/图片/KX-第2盘.png) |
| [单盘 3MF](KX免支撑摆盘-V7/KX-1-顶盖与后盖.3mf?raw=true) · 约 2 小时 36 分 · 65.90 g | [单盘 3MF](KX免支撑摆盘-V7/KX-2-主板盒与屏托.3mf?raw=true) · 约 3 小时 43 分 · 90.00 g |

两盘共 6 件，普通模式预计 **6 小时 19 分、155.90 g PETG**。使用 0.4 mm 喷嘴、0.20 mm 层高，支撑关闭。摆盘图取自双盘 3MF 的实际零件位置。第 2 盘的风扇座有一处网格相切，重新切片时请按指南核对该处预览。[打印设置与网格检查](KX免支撑摆盘-V7/打印与装配说明.md#切片与首件检查)

## 编辑模型

- 在 SolidCraft 中打开 [V7 外壳设计](KX免支撑摆盘-V7/V7-免支撑外壳.sc?raw=true) 修改六个打印件。打开 [完整装配审核](KX免支撑摆盘-V7/V7-KX装配审核.sc?raw=true) 查看参考双柱、屏幕、主板、风扇和排线路径。
- V1 至 V6 目录保留设计迭代。机架基于 Nando65 的 Trinus virtual machine，提取了柱顶轮廓和双柱网格。整机渲染替换了原主控外壳，打印平台作简化示意。[机架原作](https://www.thingiverse.com/thing:3129709) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) · [图纸与数模索引](图纸资料/图纸与数模索引.md)

社区参考件沿用各自的许可说明。部分附件请从作者处获取。[Makerbase 主板图纸](https://github.com/makerbase-mks/MKS-Robin-Nano-V1.X/tree/master/hardware) · [TFT35 尺寸图](https://ae-pic-a1.aliexpress-media.com/kf/H42268572d61c4baf90111972038295bbj.jpg) · [Kodama 装配手册](https://static.treatstock.com/static/uploads/printers/Trinus%20Assembly%20v1.1.pdf) · [Phil Maddox 转接板](https://www.thingiverse.com/thing:5415925)
