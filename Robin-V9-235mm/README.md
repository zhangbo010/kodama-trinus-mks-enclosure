**English** · [简体中文](README.zh-CN.md)

# Robin V9 · 235 mm drop-in touchscreen cover

All four V8 hooks broke during installation on the printer. V9 replaces the flexible arms and undercuts with one short locating boss at each end. Lower the cover into the two outer notches. **The bosses limit sideways movement and allow straight lift-off.** Support the display when moving the machine. Keep the load off the ribbon cable.

[Gauge and replacement cover](V9-KX-换盖与试配.3mf?raw=true) · [Cover alone](V9-KX-只换盖板.3mf?raw=true) · [All six parts](V9-KX-六件双盘.3mf?raw=true) · [Assembly](V9-Assembly.sc?raw=true)

| Underside with two locating bosses | Right boss in the top plate |
| :---: | :---: |
| ![Cover underside](V9-Underside.png) | ![Right column detail](V9-Fit.png) |

## Replacing a V8 cover

1. Clear the broken hooks from the posts. Print the [fit gauge](V9-KX-试配条.3mf?raw=true) at 100% in the same material and orientation as the cover. Align both bosses at once and lower the strip gently. The small screw reliefs face the front of the printer.
2. Both ends should sit flat and lift off freely. If either end binds, measure the width, length and spacing of the actual notches before printing the top. Forcing the part can damage it. Scaling the whole cover changes the screen screw pattern.
3. Print the cover after the gauge fits. Reuse the tray, cable duct, access panel, rear lid and board housing. Try the empty cover before installing the display and tray. Leave slack in the ribbon so it cannot lift the top. Check for rocking with light taps at the screen corners and check top access to TF and USB.

## Dimensions and trial slices

The measured outside width is 235 mm. The reference notches are 5 mm deep and 18 mm long. Each boss measures 4.4 × 16.8 mm and projects down 5.6 mm. The design leaves 0.6 mm against the inner wall and at each end of the notch. Corners have a 1.2 mm radius and the tips have a 0.9 mm lead-in at 45°. Overall height is 8 mm. The display, ribbon routing and five other parts retain their V8 geometry.

Use the flat face against the bed and the bosses pointing up. Trial settings for Kobra X were PETG, 0.4 mm nozzle, 0.20 mm layers, four walls, 20% gyroid and no support or brim. The projects contain settings and geometry only.

| Project | Plate | Parts | Estimate | Normal mode |
| --- | --- | --- | ---: | ---: |
| Replacement | 1 | Full-span gauge | 8.14 g | 23 min |
| Replacement | 2 | Cover | 28.34 g | 69 min |
| Full set | 1 | Cover, rear lid and access panel | 67.22 g | 2 h 33 min |
| Full set | 2 | Board housing, screen tray and duct | 89.84 g | 3 h 46 min |

[Editable cover](V9-Robin235.sc) · [Cover STEP](V9-Robin235.step) · [Cover STL](STL/FullWidthTop.stl) · [Gauge STEP](V9-FitGauge235.step) · [Six-part STEP](V9-Six.step) · [Six-part SolidCraft](V9-Six.sc)

STL and STEP use assembly coordinates. Use the 3MFs for print orientation. Assembly views 02 and 03 show the right and left post. Static checks covered 20 native solids. A separate check tested 50 insertion poses each for the gauge and cover, including shifts of ±0.5 mm along both axes. The STEP differences between corresponding bosses were zero. Actual fit, loosening and vibration remain untested.

![Assembled touchscreen](V9-Top.png)

Column reference adapted from [Nando65’s Trinus virtual machine](https://www.thingiverse.com/thing:3129709) with revised post spacing under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
