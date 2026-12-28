[English](development.md) · **简体中文** · [项目首页](../README.zh-CN.md)

# Kodama Trinus 完整改造记录

[← 返回作品首页](../README.zh-CN.md)

## 实测更新 · V8、R8 和 R8.1

[R8.1 双机总装](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r8.1/CNC-Dremel3000-PA6CF/R8-双Z外宽235/README.zh-CN.md) · [V8 打印机](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/main/Robin双Z外宽235-V8/README.zh-CN.md) · [合并下载](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r8.1/Trinus-235mm-R8.1-V8.zip)

![新版双机总装](renders/r81-assembly.png)

最新实测值为左右柱最外侧之间 **235 mm**。单柱仍暂按 55 mm，因此中心距 180 mm，内侧净宽 125 mm。居中屏托的单边净空约 5.18 mm。V8 后盒暂按 140 × 44 mm，四孔需另量。下文中早期的 225 mm 外宽、115 mm 净宽和 130 × 44 mm 后盒孔距保留为历史记录。

R8 将柱顶、扣钩和横梁连接座各向外移 5 mm。R8.1 恢复两根软轴的完整走线，Robin 主机向外偏 40 mm，下部两孔绕到后盒下面。红米版保留 K4 接线窗。两版仍只供断电、无刀试配。

## 早期方案 · V1 到 V7、R1 到 R7

同一套丝杆模组，两条改造路线。**V7** 保留挤出系统，把 MKS Robin TFT35 嵌进两根 Z 柱之间。**R7** 拆掉挤出总成，用原滑块夹持琢美 225 手柄，把琢美 3000 主机放到右柱背后，顶面换成红米 2，电池仓内装小政 K4。

| V7 · 3D 打印机换板与齐平顶屏 | R7 · 红米 2 与琢美软轴 CNC |
| :---: | :---: |
| [![V7 · 柱间顶屏与后置主板盒](thumbs/v7-7.jpg)](../KX免支撑摆盘-V7/图片/V7-整机装配.png) | [![R7 · 原机架与上出软轴](thumbs/r7-assembly.jpg)](renders/r7-assembly.png) |
| [装配指南](../KX免支撑摆盘-V7/打印与装配说明.md) · [双盘 3MF](../KX免支撑摆盘-V7/KX-V7-双盘完整工程.3mf?raw=true) · [六件 STEP](../KX免支撑摆盘-V7/V7-六件外壳.step?raw=true) | [整套 ZIP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/download/cnc-r7/Trinus-CNC-R7.zip) · [整机 SC](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-原机架与上出软轴.sc?raw=true) · [接线窗图纸](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-安装板开窗定位.pdf) |

[机架与孔位](#机架与孔位)　·　[打印机 V1 至 V7](#打印机-v1-至-v7)　·　[CNC R1 至 R7](#cnc-r1-至-r7)　·　[18 页图纸](drawings.zh-CN.md)　·　[63 张图片](gallery.zh-CN.md)　·　[全部素材](files.zh-CN.md)　·　[迭代快照](#迭代快照)

> **验证范围**　V7 做过数模装配和切片检查，仍需试印。R7 是结构定稿，仅供断电、无刀试装。[琢美 225 说明书](https://www.dremel.com/storage/en-ca/225-wm-259136-original%24pdf-120156-en-ca.pdf)要求避免多重弯曲，并在启动时手握手柄。图中的软轴有反向弯曲，手柄固定在滑块上，不能照图通电试切。尚未验证不锈钢加工能力。

[打印机主分支](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/main) · [CNC 开发分支](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc/dremel-3000-flex) · [R7 固定快照](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r7)

## 机架与孔位

磐纹 PANOWIN F1 的装配手册画出了固定后盒的四颗螺钉，却没有标出孔距。为补齐这个尺寸，先从 Kodama Trinus 的社区整机网格提取柱顶轮廓，再用后板、柱顶料架和滑块改装件交叉比对。**量孔距之前，先确认图纸对应哪个安装面。**

| 拿尺子量哪里 | 模型或参考件的尺寸 | 这组尺寸决定什么 |
| --- | --- | --- |
| 两根 Z 柱内侧最窄处 | 每柱宽 55 mm，中心距 170 mm，净宽 115 mm | 顶盖总宽 225 mm。屏托宽 114.64 mm，居中时每边只剩 0.18 mm。 |
| 两根 Z 柱背面的内排孔 | 横向 130 mm，纵向 44 mm | V6、V7 后盒。孔心在中线左右各 65 mm，距柱顶 27 和 71 mm。 |
| 社区后板转接件 | Phil Maddox 两版为 135 × 45 mm，Greg 的 DXF 约为 135.05 × 45 mm | 若实机符合这组孔，V7 左右各差 2.5 mm。先改底壳孔位，再核对风扇和螺钉空间。 |
| 拆下挤出挂板后的 X 滑块 | 四孔暂按 45 × 45 mm | CNC 手柄夹座。先印 [2 mm 试配片](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/STL/FitGauge.stl)，对孔并试靠手柄外径。 |
| 右 Z 柱自身的背面两列孔 | 横向 40 mm，纵向 66 mm | R6、R7 主机座。取距柱顶 27 和 93 mm 的两排，避开原底板。 |

以上均为模型值或参考件测量值。原厂独立柱体加工图尚未取得，磐纹 F1 与 Trinus 的整机互换性也待实测。左右一律按人站在机器正面确定。

[原始资料与来源](../图纸资料/图纸与数模索引.md) · [整机参考 STL](../图纸资料/Thingiverse-柱顶基准/3129709/Trinus.STL) · [柱顶基准 DXF](../Z柱间嵌屏-V2/柱顶俯视安装基准-mm.dxf) · [后板四孔 DXF](../图纸资料/Kodama-Trinus-参考/Gregory-Holloway/Trinus-四孔参考板-mm.dxf) · [转接板 R2](../图纸资料/Thingiverse-柱顶基准/5415925/PM_Trinus_Adapter_plate_E3V3_R2.stl) · [转接板 R3](../图纸资料/Thingiverse-柱顶基准/5415925/PM_Trinus_Adapter_plate_E3V3_R3_.stl)

## 打印机 V1 至 V7

### V1 至 V4 · 屏幕从后盒移到柱间

V1 把横屏架在后主板盒上沿。这样走线短，但屏幕跟着后盒向后伸。V2 将屏托独立出来，用两侧横耳搭住柱顶，中间下沉 14 mm。屏幕终于位于两柱之间，236 mm 宽的双耳却超出了原机 225 mm 的宽度。

V3 让玻璃和面板齐平，二者仍高出柱顶 22 mm。为确认排线能装进去，单独做了透视装配，把屏端、右柱绕行和主板 JP1 放到同一张图里。V4 再把触摸面降到柱顶零平面，取消磁吸接口盖，让 TF 卡和 USB 从上方直插。40 mm 风扇换成横向安装的 25 × 25 × 10 mm 风扇，驱动散热片两侧留出进排风格栅。

<details>
<summary>展开 V1 至 V4 的屏幕位置、排线和接口对照</summary>

| V1 · 屏幕放在后盒上沿 | V2 · 双耳屏托跨过柱顶 |
| :---: | :---: |
| [![V1 · 屏幕放在后盒上沿](thumbs/v1-1.jpg)](../顶置屏与后主板壳-V1/顶部视图与装配.png) | [![V2 · 双耳屏托跨过柱顶](thumbs/v2-1.jpg)](../Z柱间嵌屏-V2/柱间屏-顶部与整机.png) |

| V3 · 平顶和排线路径 | V3 · 后上方与接口 |
| :---: | :---: |
| [![V3 · 平顶和排线路径](thumbs/v3-2.jpg)](../平顶嵌屏与内置风冷-V3/柱顶外观与排线.png) | [![V3 · 后上方与接口](thumbs/v3-1.jpg)](../平顶嵌屏与内置风冷-V3/后上方合盖与插口位置.png) |

| V4 · TF 和 USB 顶部直插 |
| :---: |
| [![V4 · TF 和 USB 顶部直插](thumbs/v4-1.jpg)](../柱间齐平直插-V4/V4-后上方与直插接口.png) |

</details>

### V5 和 V6 · 一体顶盖怎样扣住柱顶

V5 把两侧裸露的柱顶和屏框合成一块盖板。V6 让盖板向下延伸，四个扣钩沿柱侧凹槽扣住顶板下沿。每个扣臂下伸 13.2 mm，钩尖名义伸入 0.72 mm。顶盖靠卡扣定位，后盒另由四颗螺钉承重。把后盒设为半透明后，原先按社区后板布置的孔与柱孔错开，才有了上表中的两套孔距。

| V6 · 透过后盒核对四孔 | V6 · 右柱扣钩抓住顶板下沿 |
| :---: | :---: |
| [![V6 · 透过后盒核对四孔](thumbs/v6-3.jpg)](../柱顶卡扣与安装孔校正-V6/V6-正后方四孔同轴.png) | [![V6 · 右柱扣钩抓住顶板下沿](thumbs/v6-1.jpg)](../柱顶卡扣与安装孔校正-V6/V6-右柱扣钩放大剖面.png) |

<details>
<summary>展开 V5 一体顶盖和 V6 综合剖面</summary>

| V5 · 屏框和两端柱盖连成一体 | V6 · 安装孔和卡扣剖面 |
| :---: | :---: |
| [![V5 · 屏框和两端柱盖连成一体](thumbs/v5-1.jpg)](../双柱一体顶盖-V5/V5-双柱一体顶盖后上方.png) | [![V6 · 安装孔和卡扣剖面](thumbs/v6-2.jpg)](../柱顶卡扣与安装孔校正-V6/V6-安装孔与卡扣剖面.png) |

</details>

### V7 · 按打印方向拆成六件

V7 把屏托、排线槽和检修侧片做成独立件。装配时可以先锁好排线，再从侧面合上。参考 [Prusa Bear 的 LCD 罩](https://github.com/gregsaun/prusa_i3_bear_upgrade/tree/master/optional_parts/lcd_cover)，水平风扇孔顶部收尖，格栅两端改成 45° 斜边，机架孔首层加导入倒角。这样顶盖的外观面可以贴床，四个扣钩朝上长出来。

| V7 · 合盖后从上方插卡和接线 | V7 · 打开后盖看风道和排线 |
| :---: | :---: |
| [![V7 · 合盖后从上方插卡和接线](thumbs/v7-5.jpg)](../KX免支撑摆盘-V7/图片/V7-后上方合盖.png) | [![V7 · 打开后盖看风道和排线](thumbs/v7-6.jpg)](../KX免支撑摆盘-V7/图片/V7-开盖内部.png) |

Robin Nano V1.2 竖装，Robin TFT35 V1.0 横放。从机后看，TF 在左、USB 在右。软排线从机器右侧下行，模型路径约 105 mm，另计插入和检修余量。先核对排线接点方向，再确定长度。风扇横吹驱动散热片，实机温升待测。

| Kobra X 第 1 盘 · 65.90 g | 第 2 盘 · 90.00 g |
| :---: | :---: |
| [![第 1 盘 · 顶盖、后盖和侧片](thumbs/v7-3.jpg)](../KX免支撑摆盘-V7/图片/KX-第1盘.png) | [![第 2 盘 · 底壳、托盘和排线槽](thumbs/v7-4.jpg)](../KX免支撑摆盘-V7/图片/KX-第2盘.png) |
| 顶盖、后盖、检修侧片 | 主板底壳、屏幕托盘、排线槽 |
| [单盘 3MF](../KX免支撑摆盘-V7/KX-1-顶盖与后盖.3mf?raw=true) · 约 2 小时 36 分 | [单盘 3MF](../KX免支撑摆盘-V7/KX-2-主板盒与屏托.3mf?raw=true) · 约 3 小时 43 分 |

两盘采用 260 × 260 mm 热床、0.4 mm 喷嘴、0.20 mm 层高和 PETG，切片时关闭支撑。预计合计 **6 小时 19 分、155.90 g**。第 2 盘风扇座下方有约 1.5 mm 的网格相切边，重新切片时检查最下排格栅、螺孔和外壁是否连续。

[可编辑外壳](../KX免支撑摆盘-V7/V7-免支撑外壳.sc?raw=true) · [KX 装配审核](../KX免支撑摆盘-V7/V7-KX装配审核.sc?raw=true) · [完整装配](../KX免支撑摆盘-V7/V7-完整装配审核.sc?raw=true) · [六件 STL](../KX免支撑摆盘-V7/STL) · [打印设置与装配顺序](../KX免支撑摆盘-V7/打印与装配说明.md)

<details>
<summary>展开六件排布和装配细节</summary>

| 两盘六件的摆放位置 |
| :---: |
| [![两盘六件的摆放位置](thumbs/v7-1.jpg)](../KX免支撑摆盘-V7/KX-六件摆盘.png) |

| V7 · 零件与打印细节 |
| :---: |
| [![V7 · 零件与打印细节](thumbs/v7-2.jpg)](../KX免支撑摆盘-V7/V7-装配与打印细节.png) |

</details>

## CNC R1 至 R7

### R1 和 R2 · 把主机重量留在机架上

整套挤出头和挂板拆下，保留 X 滑块。PA6-CF 主座直接对准四孔，上下两片压盖夹住琢美 225 手柄。两处夹持带中心相距 25 mm，夹径暂取 22 mm。较重的琢美 3000 留在固定机架上。R2 先试了右柱侧挂，用短杆看收纳，用长杆检查软轴走线。

| R1 · 夹座、压盖和安装面 | R2 · 琢美 225 手柄与压盖 |
| :---: | :---: |
| [![R1 · 夹座、压盖和安装面](thumbs/r1-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/夹座分解.png) | [![R2 · 琢美 225 手柄与压盖](thumbs/r2-7.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/软轴手柄.png) |

**为什么不能从夹座刚度推断整机可以铣不锈钢？** R2 的计算中，10 N 横向静载让理想贴合的夹座产生约 2.4 至 8.4 μm 弹性位移。这只计算了三个打印件和紧固件。输出轴承、夹头、刀具悬伸、滑台、框架及工件装夹都会叠加变形。所以还要测量刀尖相对工件的实际位移。

[夹座 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/PA6CF-夹持座.step?raw=true) · [三件摆盘](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/PA6CF-夹持座三件摆盘.3mf?raw=true) · [手柄参考 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/Flex225-外形参考.step?raw=true) · [主机参考 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/D3000-外形参考.step?raw=true) · [受力分析](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/受力分析.md) · [计算与原始数据](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/计算)

<details>
<summary>展开 R1 试装、R2 侧挂和受力图纸</summary>

| R1 · 去掉挤出总成后的整机 | R1 · 滑块上的两道夹持带 |
| :---: | :---: |
| [![R1 · 去掉挤出总成后的整机](thumbs/r1-2.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/整机试装.png) | [![R1 · 滑块上的两道夹持带](thumbs/r1-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/滑块直装.png) |

| R2 · 右柱短杆收纳 | R2 · 从机后看原立杆 |
| :---: | :---: |
| [![R2 · 右柱短杆收纳](thumbs/r2-2.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/右柱收纳.png) | [![R2 · 从机后看原立杆](thumbs/r2-6.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/背面连接.png) |

| R2 · 旧吊销和防摆托 | R2 · 长杆软轴路径 |
| :---: | :---: |
| [![R2 · 旧吊销和防摆托](thumbs/r2-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/主机吊座.png) | [![R2 · 长杆软轴路径](thumbs/r2-8.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/长杆走线.png) |

| R2 · 短杆与长杆位置 | R2 · 连接板和立杆孔位 |
| :---: | :---: |
| [![R2 · 短杆与长杆位置](thumbs/r2-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/图纸/01-侧挂位置.png) | [![R2 · 连接板和立杆孔位](thumbs/r2-4.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/图纸/02-立杆孔位.png) |

| R2 · 10 N 静载算例和变形范围 |
| :---: |
| [![R2 · 10 N 静载算例和变形范围](thumbs/r2-5.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/图纸/03-夹座受力.png) |

</details>

### R3 和 R4 · 把下位机移进红米 2 电池仓

R3 把两台机放进同一张图。左侧 A 版保留 Robin TFT35，右侧 B 版换成横放的红米 2。此时手机只做上位机，仍通过 OTG 连接后置 Robin Nano。R4 改用小政 K4，板卡、接头和内部线束收进红米 2 的电池仓。B 版由此取消后板盒和外接 USB 回路，两台都移除了机身前面的小屏。

| R3 · 前屏和外置 OTG 仍在 | R4 · 前屏移除，右机取消后盒 |
| :---: | :---: |
| [![R3 · 前屏和外置 OTG 仍在](thumbs/r3-pair.jpg)](renders/r3-pair.png) | [![R4 · 前屏移除，右机取消后盒](thumbs/r4-pair.jpg)](renders/r4-pair.png) |

<details>
<summary>展开两版顶座、后盒插口、双机装配图和 K4 电池仓</summary>

| R3 · 同比例双版图纸 | R4 · 移除前置屏的双版图纸 |
| :---: | :---: |
| [![R3 · 同比例双版图纸](thumbs/r3-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R3-红米2上位机/双版对照.png) | [![R4 · 移除前置屏的双版图纸](thumbs/r4-2.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/双版对照.png) |

| R3 · 红米 2 柱顶座 | R3 · 后盒与外接 USB |
| :---: | :---: |
| [![R3 · 红米 2 柱顶座](thumbs/r3-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R3-红米2上位机/红米2顶座.png) | [![R3 · 后盒与外接 USB](thumbs/r3-2.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R3-红米2上位机/后盒插口.png) |

| R3 · 未开窗的安装板底面 | R4 · 电池仓内的 K4 占位 |
| :---: | :---: |
| [![R3 · 未开窗的安装板底面](thumbs/r3-back.jpg)](renders/r3-back.png) | [![R4 · 电池仓内的 K4 占位](thumbs/r4-4.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/电池仓.png) |

| R3 · 双机长杆走线 |
| :---: |
| [![R3 · 双机长杆走线](thumbs/r3-tall.jpg)](renders/r3-tall.png) |

</details>

[R3 双机同图](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R3-红米2上位机/Trinus-双版同图.sc?raw=true) · [R4 拆去前屏的双机图](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/R4-去前屏双版同图.sc?raw=true) · [K4 开仓模型](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/红米2-电池仓开盖.sc?raw=true) · [原机架单机封箱](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/原机架-仅加2020封箱.sc?raw=true)

### R4 和 R5 · 分开处理承力和封箱

为控制噪声和方便清洁，R4 在原机外面加了一套独立的 2020 型材框，前门可拆。5 mm 亚克力嵌入名义 6 mm 槽口。先用 40 × 50 mm 试片确认手里型材的实际槽宽、槽深和胶条厚度，再下整板。箱壁可更换法兰配 Ø32 mm 圆管套，戴森 V7、V8、V10、V11 或 V15 快拆另配转接头，需核对实物。该口只预留停机后的普通清洁，不能用家用吸尘器抽取金属切屑、热屑或加工细粉尘。隔声量、温升和防护能力未实测。

R5 单独试了 3030 承重框架，连带改变底座、平台和连接孔位。最终装配沿用 R4 的原主框架、原底板和工作台，2020 只用在外围与前门。**采用 R7 时，封箱按 R4 下料，避开 R5 的底板定位图。**

| R4 · 型材槽口与亚克力入槽剖面 | R4 · 停机清洁口法兰 |
| :---: | :---: |
| [![R4 · 型材槽口与亚克力入槽剖面](thumbs/r4-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/槽口剖面与型材下料.png) | [![R4 · 停机清洁口法兰](thumbs/r4-port.jpg)](renders/r4-port.png) |

| 2020 封箱 | 型材净长 | 亚克力 | 对应图纸 |
| --- | ---: | ---: | --- |
| 矮箱收纳 | 6,836 mm | 5 片 | [下箱 DXF](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/DXF/A-下箱五片.dxf) · [装配 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/亚克力下箱.step?raw=true) |
| 高罩整套 | 13,956 mm | 9 片 | [高罩 DXF](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/DXF/B-高罩整套九片.dxf) · [装配 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/亚克力高罩总成.step?raw=true) |

[槽口试片](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/DXF/00-试配40x50.dxf) · [型材切长](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/2020型材下料.csv) · [板件清单](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/封箱/亚克力板件清单.csv) · [封箱与清洁接口](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/README.md) · [3030 独立方案](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R5-3030主框与2020封箱/README.md)

<details>
<summary>对照 R4 原机架和 R5 型材主框</summary>

| R4 · 2020 矮箱 | R4 · 长杆高罩 |
| :---: | :---: |
| [![R4 · 2020 矮箱](thumbs/r4-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/亚克力封箱.png) | [![R4 · 长杆高罩](thumbs/r4-5.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/长杆高罩.png) |

| R5 · 3030 承重框架 | R5 · 换框后的裸机 |
| :---: | :---: |
| [![R5 · 3030 承重框架](thumbs/r5-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R5-3030主框与2020封箱/3030承重框架.png) | [![R5 · 换框后的裸机](thumbs/r5-4.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R5-3030主框与2020封箱/裸机总装.png) |

| R5 · 柱背连接块 | R5 · 独立底座装入外箱 |
| :---: | :---: |
| [![R5 · 柱背连接块](thumbs/r5-2.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R5-3030主框与2020封箱/机后连接.png) | [![R5 · 独立底座装入外箱](thumbs/r5-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R5-3030主框与2020封箱/槽嵌封箱.png) |

| R5 · 长杆和高罩 |
| :---: |
| [![R5 · 长杆和高罩](thumbs/r5-5.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R5-3030主框与2020封箱/长杆总装.png) |

</details>

### R6 · 把主机嵌到右 Z 柱背后

为了让软轴接头朝上，取消原来的立杆、吊座、吊销和绑带。一个 PA6-CF 打印座用右柱背面四孔固定。主机从上方放入，尾部锥面承重，M4 横栓限制上窜。侧槽让出电源线，底部给挂环留空，背面开窗露出调速开关。

| R6 · 用柱背原孔安装嵌座 | R6 · 主机落座，开关朝后 |
| :---: | :---: |
| [![R6 · 用柱背原孔安装嵌座](thumbs/r6-5.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/柱背安装.png) | [![R6 · 主机落座，开关朝后](thumbs/r6-2.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/主机入座.png) |

把主机移到柱背后，接头必须先向上出线，再回到前方手柄。按 807 mm 自由段计算，285 个位置中最小弯曲半径约 153.0 mm，距手册建议下限 152.4 mm 只有约 0.6 mm。计算未计入自重、线材刚度和运动惯性，反向弯曲仍与手册要求冲突。**矮箱只看收纳，高罩只看走线占用。**

[一体座 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/R6-一体嵌座.step?raw=true) · [单件摆盘](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/R6-KX单件摆盘.3mf?raw=true) · [孔位与剖面](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/R6-柱背装配与剖面.pdf) · [285 点采样](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/回弯半径采样.csv) · [试配顺序](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/README.md)

<details>
<summary>展开 R6 背面、嵌座、装入过程和软轴回弯</summary>

| R6 · 从机后看右柱 | R6 · 矮箱收纳位置 |
| :---: | :---: |
| [![R6 · 从机后看右柱](thumbs/r6-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/后视总装.png) | [![R6 · 矮箱收纳位置](thumbs/r6-6.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/矮箱收纳.png) |

| R6 · PA6-CF 一体嵌座 | R6 · 取下限位横栓后竖直装入 | R6 · 接头朝上的软轴回弯 |
| :---: | :---: | :---: |
| [![R6 · PA6-CF 一体嵌座](thumbs/r6-4.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/嵌座.png) | [![R6 · 取下限位横栓后竖直装入](thumbs/r6-7.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/装入方向.png) | [![R6 · 接头朝上的软轴回弯](thumbs/r6-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/上出软轴.png) |

</details>

### R7 · 从柱间接到电池仓

R6 装配里，整块手机安装板挡住了 K4 接头。电池仓中心相对机架中线向左偏 24 mm。按这个位置，在安装板、背面加强筋和可拆后盖参考件上开出 **65 × 56 mm、圆角 R2** 的通窗。四个压角和柱顶卡扣仍可复用。

| R7 · 安装板和加强筋同时开窗 | R7 · 两柱之间的三个接头位置 |
| :---: | :---: |
| [![R7 · 安装板和加强筋同时开窗](thumbs/r7-2.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/开窗安装板.png) | [![R7 · 两柱之间的三个接头位置](thumbs/r7-1.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/两柱间接线.png) |

接头按占位外形每边再留 1 mm，在图示姿态下，三个插接位置都能向下直通至柱顶以下 45 mm。真实 K4 的接插件和出线方向尚未实测。先核对插头、线束转弯和滑块行程。定位纸样只用于安装板。

| 现在要做什么 | 打开这些文件 |
| --- | --- |
| 已有 R6，只换开窗板 | [单件 STEP](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-只换安装板.step?raw=true) · [单件 STL](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/STL/B_RedmiDeck.stl) · [单件摆盘](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-KX只换安装板.3mf?raw=true) |
| 首次制作顶座 | [可编辑顶座](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-接线窗顶座与四压角.sc?raw=true) · [五件摆盘](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-KX顶座五件.3mf?raw=true) · [接线窗与安装说明](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/README.md) |
| 检查窗口是否偏位 | [A4 等比例图](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-安装板开窗定位.pdf) · [开窗 DXF](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-安装板开窗定位.dxf) · [接线检查 SC](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-红米2电池仓接线检查.sc?raw=true) |
| 复核整机 | [裸机](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-原机架与上出软轴.sc?raw=true) · [矮箱](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-矮箱收纳.sc?raw=true) · [高罩](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/R7-高罩完整走线.sc?raw=true) |

| R7 · 矮箱收纳，省略软轴自由段 | R7 · 电池仓与开窗对齐 |
| :---: | :---: |
| [![R7 · 矮箱收纳，省略软轴自由段](thumbs/r7-case.jpg)](renders/r7-case.png) | [![R7 · 电池仓与开窗对齐](thumbs/r7-3.jpg)](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/电池仓接线窗.png) |

<details>
<summary>展开 R7 高罩、接头近景和 SolidCraft 底面视图</summary>

| R7 · 高罩与完整软轴路径 | R7 · 接头和线束占位近景 |
| :---: | :---: |
| [![R7 · 高罩与完整软轴路径](thumbs/r7-high.jpg)](renders/r7-high.png) | [![R7 · 接头和线束占位近景](thumbs/r7-close.jpg)](renders/r7-close.png) |

| R7 · 接线窗底视 | R7 · 从机后仰视开口 |
| :---: | :---: |
| [![R7 · 接线窗底视](thumbs/r7-bottom.jpg)](renders/r7-bottom.png) | [![R7 · 从机后仰视开口](thumbs/r7-rear.jpg)](renders/r7-rear.png) |

</details>

## 图纸和渲染图

[18 页 CNC 图纸合订本](Trinus-CNC-Drawings.pdf?raw=true) · [按页预览与原始 PDF](drawings.zh-CN.md) · [按版本浏览全部图片](gallery.zh-CN.md) · [逐件素材索引](files.zh-CN.md)

合订本保留各页原始幅面。R2 至 R6 为 A3，R7 最后一页是 A4 定位图。打印定位图时选实际大小，先量图下方的 50 mm 标尺。旧图展示当时的设计，R7 的用件组合见下表。

| R7 沿用的部分 | 取自 | 在本版中的作用 |
| --- | --- | --- |
| X 滑块主座、上下压盖、试配片 | [R1](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/README.md) | 约束 225 手柄 |
| 主机与手柄参考外形 | [R2](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/README.md) | 核对外形和安装空间，不采用旧侧挂件 |
| 原机架、底板、2020 框、门和亚克力 | [R4](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R4-小政K4与亚克力封箱/README.md) | 保留机器和外箱各自的承力结构 |
| 机后主机座与软轴位置 | [R6](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R6-Z柱背嵌式主机座/README.md) | 右柱背面安装，接头朝上 |
| 红米 2 顶座及完整装配 | [R7](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R7-红米电池仓接线窗/README.md) | 电池仓接线窗和三套装配视图 |

## 迭代快照

打印机 V1 至 V7 分别保存在独立目录中。CNC R1 至 R7 均有固定标签，R4 双版和单机版分开保存。改版时先复制源文件，在新目录中连同图纸、渲染和摆盘另存。下载 [R7 发布包](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/releases/tag/cnc-r7) 可一次取得定稿使用的各代零件。

| 打印机原目录 | CNC 固定快照 |
| --- | --- |
| [V1 · 后盒上沿的独立横屏](../顶置屏与后主板壳-V1) | [R1 · 滑块直装夹座](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r1) |
| [V2 · 双耳屏托下沉到柱间](../Z柱间嵌屏-V2) | [R2 · 右柱侧挂、手柄与静载分析](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r2) |
| [V3 · 玻璃齐平、磁吸盖与排线](../平顶嵌屏与内置风冷-V3) | [R3 · TFT35 与红米 2 双机对照](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r3) |
| [V4 · 齐平直插与横向风冷](../柱间齐平直插-V4) | [R4 · K4 内置与 2020 嵌板封箱](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r4) · [原机架单机版](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r4-single) |
| [V5 · 屏框与柱顶合为一件](../双柱一体顶盖-V5) | [R5 · 3030 承重框架独立方案](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r5) |
| [V6 · 柱侧卡扣和后盒四孔](../柱顶卡扣与安装孔校正-V6) | [R6 · 右柱背嵌座与上出软轴](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r6) |
| [V7 · 六件外壳和 Kobra X 双盘](../KX免支撑摆盘-V7) | [R7 · 电池仓接线窗与整机定稿](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/tree/cnc-r7) |

## 资料来源与许可

- [Nando65 的 Trinus virtual machine](https://www.thingiverse.com/thing:3129709) 提供双柱和整机参考几何，按 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) 署名。项目提取柱顶与孔位，替换控制器外壳，在 CNC 版移除挤出头并加入手柄夹座。
- [paulliu 柱顶料架](https://www.thingiverse.com/thing:2119395)、[Greg_The_Maker 转接件](https://www.thingiverse.com/thing:2179027) 和 [Phil Maddox 后板](https://www.thingiverse.com/thing:5415925) 分别用于核对顶板、滑块和后板。各来源附件保留各自许可，见[参考件与授权](files.zh-CN.md#参考资料)。
- [Makerbase 硬件图纸](https://github.com/makerbase-mks/MKS-Robin-Nano-V1.X/tree/master/hardware) · [TFT35 尺寸图](https://ae-pic-a1.aliexpress-media.com/kf/H42268572d61c4baf90111972038295bbj.jpg) · [Kodama 装配手册](https://static.treatstock.com/static/uploads/printers/Trinus%20Assembly%20v1.1.pdf) · [琢美 3000 与 225 参考来源](https://github.com/zhangbo010/kodama-trinus-mks-enclosure/blob/cnc-r7/CNC-Dremel3000-PA6CF/R2-Z侧挂/README.md#原始图纸和外形边界)
