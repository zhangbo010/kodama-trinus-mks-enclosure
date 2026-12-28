**English** · [简体中文](README.zh-CN.md) · [Project](../README.md)

# Robin V10 · Four screws from the top

Four **M3×10 socket head cap screws** pass through the bezel and the original TFT35 mounting holes into hex nuts in the screen back (`DisplayTray`). The enclosure behind the motherboard has a separate `RearCover` with four M3×6 screws. The 235 mm top keeps the two V9 locating bosses. The tray and rear chassis secure the assembly to the Z columns.

[SolidCraft assembly](V10-Assembly.sc?raw=true) · [Section](V10-Section.sc?raw=true) · [Screen pair STEP](V10-Screen.step?raw=true) · [Six parts STEP](V10-Six.step?raw=true)

![Four socket heads around a flush display](V10-Top.png)

## Check one corner first

1. Disconnect power. The [TFT35 V1.0 drawing](https://ae-pic-a1.aliexpress-media.com/kf/H42268572d61c4baf90111972038295bbj.jpg) gives a 102 × 57 mm pattern, four Ø3 mm holes and a 1.5 mm board. **An M3 screw has zero nominal clearance in these holes.** Check that it slips through each hole by hand and that the post faces clear all components. Stop if it binds. Never enlarge the PCB holes or use screw tension to pull them into alignment.
2. Print the [M3 test corner](V10-KX-M3试装角.3mf?raw=true). Both pieces are direct crops from the front right of the production solids. Simulate the board with a drilled 1.5 mm shim. Seat the nut fully and check that it stays put as the screw turns. Check both ends sit below the surfaces. The [V9 full-span gauge](../Robin-V9-235mm/V9-KX-试配条.3mf?raw=true) still checks the column notches.
3. For a screen upgrade, replace the bezel and screen back together. Check the space for the two tray screw heads if retaining a V9 chassis. V10 adds recesses here. Use the full six-part set to move the fan, cable duct and rear panel to M3 as well.

| Top view | Front right section |
| :---: | :---: |
| ![Screw placement](V10-Screen.png) | ![A silver screw passes through the green PCB to a gold nut](V10-Section.png) |

The blue bezel has Ø6.4 × 3.2 mm flat-bottom counterbores. Both printed parts have Ø3.4 mm clearance holes. The dark gray back has rear-loading hex pockets 5.8 mm across flats and 4.4 mm deep. With a Ø5.5 × 3 mm head and a 5.5 mm AF × 2.4 mm nut, the head sits 0.2 mm below the flush glass. The tip passes the nut by 0.6 mm and stays 1.4 mm inside the back. Two crossed 0.2 mm bridge steps form each pocket shoulder.

## Kobra X plates

PETG, 0.4 mm nozzle, 0.20 mm layers, four walls, 20% gyroid, supports and brim off. Keep the finished face of the bezel and the nut openings of the back on the bed. Slice at 100%. The projects contain geometry and settings only.

| AnycubicSlicerNext project | Contents | Estimate | Normal mode |
| --- | --- | ---: | ---: |
| [Test corner](V10-KX-M3试装角.3mf?raw=true) | Two matching samples | 1.64 g | 8 min 31 s |
| [Screen pair](V10-KX-屏幕两件.3mf?raw=true) | Bezel and screen back | 50.93 g | 2 h 03 min |
| [Full set](V10-KX-六件双盘.3mf?raw=true) plate 1 | Bezel, motherboard cover, duct panel | 67.35 g | 2 h 33 min |
| Full set plate 2 | Chassis, screen back, cable duct | 90.13 g | 3 h 47 min |

## Hardware and assembly

The full set uses 28 M3 socket head screws, 0.5 mm pitch, a 2.5 mm hex key and four plain M3 nuts. Lengths are under the head. Measure the Ø2.5 mm printed pilots and tap them for M3 before installing electronics. Use a bottoming tap in shallow blind holes. Check usable thread depth and remove chips.

| Joint | Screws | Fit |
| --- | --- | --- |
| Bezel to screen back | 4 × M3×10 | From above into the four rear nuts |
| Chassis to screen back | 2 × M3×6 | Up through the empty enclosure |
| Cable duct ears | 2 × M3×6 | From the empty enclosure towards the front |
| Duct panel | 4 × M3×5 | Into the widened lands. Use the V10 panel and duct together |
| Chassis to columns | 4 × M3×6 | Verify M3 threads, 140 × 44 mm spacing and 3.8 mm available engagement on the machine |
| Robin Nano V1.2 | 4 × M3×6 | Into the standoffs. Check electrical clearance at each head |
| Rear cover | 4 × M3×6 | From behind the machine |
| Internal 2510 fan | 4 × M3×8 | Through the side grille into a compatible fan with a 20 × 20 mm pattern and at least 3.8 mm of usable M3 thread. Do not force screws into plain Ø2.5 mm holes |

1. Connect the ribbon and feed it through the slot on the right. Seat the four nuts from the back. Hold them temporarily with tape. Align the board and bezel. Start all four screws and tighten diagonally by hand until snug. Remove the tape and check the PCB stays flat and the glass sits flush without pressure.
2. Join the empty chassis, tray and duct on the bench. Lay in the ribbon with slack, check the edges and close the side panel. Lower the locating bosses into the column notches. Secure the four column screws.
3. Install the fan and board. Check the ribbon clears all screws and blades, check free fan rotation, then fit the rear cover. Test TF and USB access from above. Lift the machine by the frame.

![Four nut pockets and the ribbon slot](V10-Tray.png)

## Files and checks

[Screen pair SC](V10-Screen.sc) · [Six parts SC](V10-Six.sc) · [Six STLs](STL) · [Test corner STEP](Fit/Corner.step) · [Screen commands](V10-Screen.json) · [Full commands](V10-Six.json)

The SolidCraft assembly passed a static interference check on 52 native bodies. The column and folded ribbon meshes were checked separately. The six STLs are closed single solids. All four plate layouts were sliced. Threads are simplified, with core diameters representing tapped engagement. Both sample solids matched the corresponding STEP cuts with zero Boolean difference. The outside span was measured at 235 mm. The 55 mm column width remains provisional. Physical fit, thread strength and fan compatibility still need testing.

Column geometry adapted from [Nando65’s Trinus virtual machine](https://www.thingiverse.com/thing:3129709) under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), with spacing adjusted to the measured span. Hardware references include [NBK socket head screws](https://www.nbk1560.com/images/en-US/product/technical_data/rokkaku_bolt_NBK/rokkaku_bolt_NBK_1.pdf) and [MISUMI DIN 934 nuts](https://fr.misumi-ec.com/pdf/ds/AAU1/AAU1_DIN_934_Stahl_8_ni_data_sheet_en1.pdf).
