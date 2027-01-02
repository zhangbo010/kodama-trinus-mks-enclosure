**English** · [简体中文](README.zh-CN.md) · [Project](../../README.md)

# R9 · A wider clamp and a dust shoe around the cutter

One full-width bridge replaces two narrow straps. A removable shoe surrounds the cutter and bolts to the saddle below the carriage. Removing the shoe leaves the handpiece clamp intact. The original slider, bed and 235 mm twin-column frame remain in place.

[Redmi 2 assembly](R9-Redmi2.sc) · [Robin assembly](R9-Robin.sc) · [Head](R9-Head.sc) · [Transparent view](R9-Flow.sc) · [Printable parts](R9-Parts.sc) · [STEP](R9-Parts.step)

| Mounted on the carriage | Intake seen from the work |
| :---: | :---: |
| ![Mount](mounted.png) | ![Inlet and brush ring](intake.png) |

**Unpowered fit study only. Disconnect power and remove the cutter.** The previous mount was never printed or tested. The reported reference conditions are a 3 mm cutter, 1 mm cut and 1 mm/s (60 mm/min) feed. Material, rpm, flute count and engagement in the other direction are unknown. These numbers establish neither a cutting force nor a safe feed. Stainless milling remains unverified.

The [Dremel 225 instructions](https://www.dremel.com/storage/en-us/225-02-211625-original%24pdf-120156-en-us.pdf) require a firm hand grip during startup and restrict shaft bending. Automatic startup with a clamped handpiece conflicts with those instructions. A powered design needs a spindle approved for fixed mounting and the expected radial loads. Assess impact containment, door interlocks, emergency stop and eye protection independently. The brush cannot contain a broken cutter. The acrylic box has no verified impact rating. [Machine guarding guidance](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212)

## Design changes

| Feature | R8.1 | R9 |
| --- | --- | --- |
| Contact | Two 12 mm bands, 13 mm gap | Continuous 37 mm on a nominal Ø22 barrel |
| Minimum bridge section behind bore | 7 mm | 12 mm |
| Material beneath M3 carriage screw heads | 5.8 mm | 9.8 mm |
| Axis to carriage face | 32 mm | 32 mm |
| Chip capture | Cabinet cleanup port | Annular inlet, chamber and upward Ø32 mm OD takeoff |

The vertical tip offset remains 78 mm. Measure the barrel at both ends and the middle in two perpendicular directions before printing. The reference has only 38 mm of straight barrel, leaving about 0.5 mm per end. Keep the clamp off tapers, soft grip, seams and the lock button. Reprofile it if needed. GripDia controls both halves and rebuilt at 22.3 mm. Each side has 2.4 mm closing clearance. Check bolt tips never reach the slider.

![Transparent head](flow.png)

A 36 mm opening around a 25 mm sleeve gives a 5.5 mm radial slot, about 527 mm². The hose stem bore is 26 mm. A 20 mm isolation bore clears the 11.3 mm collet envelope by 4.35 mm radially. The standalone head has a 3 mm tool reference. Full assemblies retain the original 3.175 mm mesh. Neither predicts actual runout or stickout.

The flexible brush is a purchased part, nominal ID 46 mm, OD 52 mm and exposed length 9 mm. Six pairs of Ø1.8 mm holes let the backing be laced to the removable plate. Secure ends inside the chamber and check retention all around. The modeled brush extends 2.6 mm past the tip. At 1 mm immersion it would need 3.6 mm of compliance. The lowest rigid fastener would clear a flat work surface by only 4 mm. Recheck every clamp, fixture and tool length.

Support the hose above the mechanism with slack for travel. Check the 32 mm stem against the hose, clamp and cabinet port. Match the industrial collector to the material and hazards. **Keep the household Dyson away from machining dust, metal chips, sparks and hot debris.** [V8 intended use](https://oldmedia.dyson.com/medialibrary/Files/Dyson/Support/downloads/UK/floorcare/Manuals/V8_SV10_Absolute_Manual.pdf#page=12) · [Combustible dust guidance](https://www.osha.gov/publications/shib073105)

## Print and assemble

[Plate 1 · Clamp](R9-Clamp-Plate.3mf) · [Plate 2 · Dust shoe](R9-Shoe-Plate.3mf) · [STL](STL) · [SolidCraft commands](R9-Parts.json)

The two 260 × 260 mm layouts contain oriented parts only. Use a profile for the actual PA6-CF, dry stock and a suitable wear-resistant nozzle. The 0.20 mm geometric layer check found no disconnected islands. Preview the nut-pocket bridges. STL files retain assembly coordinates.

1. Seat four 7 × 7 × 3.2 mm M4 square nuts from the back. Four M3×14 screws fit the 45 × 45 mm slider pattern with 4.2 mm nominal engagement. Verify the threads and depth first.
2. Place the empty handpiece. Fit four M4×55 screws and Ø11 × 1 mm washers. Bring the bridge down diagonally and check for shell damage, slip and rotation. Nominal screw-end clearance at the rear is 1 mm.
3. Tap the 2.5 mm pilot holes for M3 and the 3.3 mm pilots for M4 before assembly. Clear all chips. Fit four M3×12 screws to the hose flange.
4. Slip the shoe over the empty collet. Use two metal spacers, 10 mm OD, 4.5 mm ID and 12 mm long. From inside the open chamber, pass two M4×25 screws with Ø9 × 1 mm washers up through the roof and spacers into the saddle, nominal engagement 8 mm.
5. Secure the brush backing. Install the bottom plate with six M3×10 screws. Remove in reverse order.

## Static comparison

The [R2 method](../R2-Z侧挂/受力分析.md) was rerun on both STEP files. A separate 10 N comparison force acts along each axis. With E = 1056.1 MPa, Poisson ratio 0.35 and 1.8 mm tetrahedral mesh size, the calculated same-axis tip displacements are as follows.

| Axis | Earlier | R9 | Reduction |
| --- | ---: | ---: | ---: |
| X | 8.440 μm | 7.842 μm | 7.1% |
| Y | 7.844 μm | 7.162 μm | 8.7% |
| Z | 1.112 μm | 1.013 μm | 8.9% |

The modeled grip sticks to a rigid barrel. The four mounting patches are fixed and M4 ties act as axial springs. Local mesh peaks at the constraints increased, for example from 0.294 to 0.329 MPa under the Y load. This does not establish strength, a safety factor or a speed limit. The comparison excludes layer failure, creep, preload, slip, shaft bearings, frame dynamics, shoe weight and hose loads. At 1.17 g/cm³ the solid clamp estimate rises from 122 to 149 g. The shoe adds about 105 g before hardware. Check the extra moving load.

[Baseline](analysis/R8.csv) · [R9](analysis/R9.csv) · [Solver](analysis/compare.py). Use Python 3.12 with gmsh, numpy, scipy and cvxopt. Run the script in the complete checkout with R8 and R9 as separate arguments.

The native parts passed static interference checks. Two mesh overlaps at the barrel were resolved by testing all five parts against the 44 original reference STEP solids. Intersection volumes were zero. Each machine was sampled at X shifts −50, 0, 50 mm and Z shifts −13.5, 0, 35 mm. The clamp, shoe and skirt cleared the reference beam, posts, base and empty bed at these nine positions. Fixtures, hose routing, dynamic shaft bends, airflow and actual chip collection remain untested.
