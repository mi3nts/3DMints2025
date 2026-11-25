# DREAM V4 — smooth structural fillets and four-corner vents

Updated 2026-11-24: threefold vent grid, nominally flush M2 collar heads, and a separate clip-on switch extension. The base and its bridge fillets are unchanged. Designed for Formlabs White Resin V5 at 0.10 mm layer height. V4 uses removable side-loaded hex nuts. Dimensions below are millimetres.

## Files

- `dreamV4-enclosure.FCStd`: complete assembly, with Top, Bottom, MINTS icon and Dream V3 electronics references.
- `dreamV4-Base.FCStd`: base and the three sensor spacers.
- `dreamV4-Top.FCStd`: cover, USB collar/clamp, switch extension and MINTS icon.
- `dreamV4-SwitchExtension.FCStd` and `.stl`: separate printable switch cap; the hidden switch solid in the CAD file is reference-only.
- `dreamV4-NutFitCoupon.FCStd`: fit coupon CAD.
- `dreamV4-print-meshes.zip`: ten individual printable STLs, including the coupon and logo.
- `dreamV4-top-airflow-preview.png`: dense cover, flush collar and separate cap detail.
- `dreamV4-enclosure-preview.png`: views rendered from the actual CAD geometry.
- `dreamV4-design-details.png`: column-root and cover nut-slot close-ups.
- `dreamV4-bridge-details.png`: side and middle bridge-junction close-ups, including the middle-pillar nut slot.
- `dreamV4-vent-pattern.png`: dimensioned view of the four-corner vent field.
- `v4_support/`: dimensions, native FreeCAD generator, checks and reports.

The base now contains 19 native, editable `Part::Fillet` features, combined through a bridge-junction union and followed by a `Part::Cut` for the nut seats, wash cavities and preserved slit. Expand the base object to inspect the fillet radii. The underlying stock and other components are BRep solids; the included Python generator reconstructs them from dimensions. This is not a fully constrained Sketcher feature tree. Existing `.form` print jobs belong to the earlier design and have not been updated for V4.

## Hardware and fits

| Location / size | Specified hardware | Nut dimensions | V4 pocket | Screw bore |
|---|---|---|---|---|
| PCB, CozIR and enclosure closure / M3 | [90591A250 nut](https://www.mcmaster.com/90591A250/), [91290A113 screw](https://www.mcmaster.com/91290A113/) | M3×0.5, 5.5 across flats, 2.4 high | 5.80 across flats ×2.70 high | Ø3.40 |
| IPS7100 and USB holder / M2 | [90591A265 nut](https://www.mcmaster.com/90591A265/), [91292A834 screw](https://www.mcmaster.com/91292A834/) | M2×0.4, 4.0 across flats, 1.6 high | 4.30 across flats ×1.90 high | Ø2.40 |

Nut dimensions were checked against the [McMaster DIN 934 catalog](https://www.mcmaster.com/products/hex-nuts/specifications-met~din-934/). The M3 socket head is Ø5.5 ×3 high; the M2 socket head is Ø3.8 ×2 high. These are cylindrical counterbores, not countersinks for flat-head screws. Relief behind each nut leaves 2.2 mm for M3 tips and 3.0 mm for M2 tips beyond the nominal pocket. M3×8 at a PCB post and M2×8 in the USB collar/clamp were checked for clearance. Screw lengths must be chosen for the actual PCB, spacer and nut stack; the user has multiple lengths.

The 0.30 mm across-flats and height allowances are design starting values for cured resin, not guaranteed printer tolerances. The hex seats retain the back faces and two parallel flats; a partial side channel admits the nut. Insertion sweeps fit, and a 30° nut rotation intersects the retaining faces in all 17 seats. This prevents continuous rotation while allowing small fitting play.

Load all nuts before fitting the electronics. The screw captures each nut after insertion. No soldering tip or glue is required. Avoid force-fitting a nut or excessive tightening in cured White V5.

## Base

- All nine PCB/sensor columns have a side-loading hex nut seat and a screw-only top clearance hole.
- Broad native FreeCAD fillets blend the column roots into the base; smaller fillets round exposed rib rims and vertical edges. Most floor-root blends use R2.0, with R1.5 at the close paired mount. Rib edge rounds use R0.8. Functional nut flats, screw holes, seating faces and the Orange Pi slit retain their required geometry.
- Bridge-to-pillar joints now have R1.5 fillets at the side pillar and R2.0 fillets around the middle shoulder and along both bridge-arm junctions. The middle node is widened from Ø16 to Ø20 to accommodate these blends; the bridge arms remain 12 mm wide ×7 mm deep. These are native Fillet features on isolated junction stock, fused into the existing base before the functional cuts.
- The middle pillar explicitly retains its side-loading M3 nut pocket: 5.80 across flats ×2.70 high, starting 2.40 mm below the mounting face, with a Ø3.40 screw bore. Its side entrance points toward negative X (slightly toward negative Z), and is checked for continuous nut insertion.
- PCB root lands now support the full foot down to the base plate. The adjacent front-left PCB/CozIR columns share one continuous flared foot, removing the crease between the previous overlapping cones.
- Most nut pockets begin 2.4 mm below the mounting face. The close front-left CozIR pocket begins 6.3 mm below it, staggered relative to the adjacent PCB nut because their axes are only 5.18 mm apart. These two channels load from opposite Z directions.
- Each column has an axial cavity extending **62% of its height**, with a solid cap, solid foot and two Ø2.6 wash/drain ports. Ordinary cavity diameter is 4.4 mm. The notched Orange Pi column uses a Ø3.6 cavity offset 1.2 mm away from the slit.
- The central CozIR support at X−10/Z−0.48 now has **two 12 mm wide ×7 mm deep beams** anchored to the left and front base annulus, plus a tapered column joining the Ø20 middle node. Previously it relied on one 8 mm wide ×3.5 mm deep cantilever. Rounded beam ends and the wider node distribute the load. This is a structural improvement, not a tested drop/impact rating.
- Its lower drain exits toward +Z so the reinforcing beam does not seal it; the path is extended to 12 mm through the widened middle node. All 18 column wash paths were checked open to the exterior.
- The Orange Pi relief is preserved: rounded cut tool X20..35.2, **Y26.6..31.6 (5 mm high)**, Z29..45, edge radius0.7. Its position and width have not moved.
- The base’s enclosure-closure screw heads use Ø6 counterbores; a 3 mm high M3 head sits approximately 0.2 mm below the outside surface.

## Top and USB holder

- The USB retaining collar is recessed into the rear wall. Its outside face is at Z73, coincident with the flat rear enclosure surface; there is 0.20 mm perimeter clearance per side and 0.20 mm depth clearance behind it.
- Two M2 screws retain the collar in side-loaded nuts inside the cradle rails. Ø4.30 ×2.00 counterbores seat nominal Ø3.80 ×2.00 heads flush with the collar and rear cover. The counterbore floor is Z71 and the head top/cover face is Z73; the floor was raised 0.20 from the previous version. Nuts remain fully inside the enclosure.
- The inner cable clamp uses another two side-loaded M2 nuts. Its slots allow 6 mm fore/aft travel. Recessed slots also put the screw heads 0.20 mm below the clamp face. The clamp is 4.6 mm thick and has enlarged end margins around its head recesses.
- The cradle remains **provisional for the cable housing**: 18×10 housing clearance, 11×5.5 collar throat. Confirm the actual extension cable housing and plug engagement before printing; the linked cable had no reliable supplied housing dimensions. Packing shims can accommodate a smaller housing.
- Four cover closure posts also use M3 nut traps, so this revision does not require glued inserts.
- The hole grid increases from 11×7 (77) to 21×11 (231) per unblocked wall: exactly three times as many grid positions. After rear USB/switch exclusions there are **827 openings**, versus 272 previously. The slightly taller 88×45 field preserves the curved rows and diagonal elongated corners; central holes remain circular. Individual ellipse sizes are reduced where needed to maintain a measured **1.423 mm minimum ligament**. Circular centers reach Ø2.00 and the longest corner holes are 4.59. Main wall thickness remains 4.5; corner posts and the perimeter frame remain intact.
- Projected open area increases from **1506.68 to 2675.28 mm² (+77.56%)**. This is an opening-area measurement, not a measured airflow or thermal-performance result. No impact or airflow testing has been performed.
- The stepped logo seat and 0.9 mm proud MINTS face are retained. The switch aperture is now **14×8**, with an 18×12 guide and nominal 2 mm guide walls, allowing the clip socket to pass from outside during installation.

## Clip-on switch extension

- Based on the supplied [E-Switch EG1224 drawing](https://configured-product-images.s3.amazonaws.com/2D/specs/EG1224.pdf) and the actual actuator in the assembly: nominal 5×4 head, 4 mm slide travel. This cap is not a universal switch knob.
- The 5.50×4.50 socket has two hooks that engage the narrow neck behind the actuator shoulder. Its rigid rear collar transfers slide force; rounded slot ends relieve the spring roots. A second pair of long, thin guide clips catches behind the cover guide, so retention does not rely only on the small actuator shoulder. Return ramps allow deliberate removal; actual retention force is untested.
- The shank is 6.2×7.0 with a solid central section around the clip reliefs. A rounded 9×10 external paddle projects **3.5 mm** beyond the cover. Its shoulder limits inward overtravel.
- Assemble the electronics and cover first, align the cap with the switch’s current position, and press it straight through the rear guide until the clips engage. Slide it through the 4 mm travel; do not force it against a hard stop. The geometry was checked at nine positions and for a straight insertion path with the snap arms allowed to flex.
- Wash the open clip slots thoroughly and fully post-cure before fitting. Keep print supports off the hook faces, socket, spring slots and sliding surfaces. The narrow hook detail should be checked carefully at 0.10 mm layers. Test the cured cap on the physical switch before regular use; actuator manufacturing tolerance and resin shrinkage can change fit. If it binds or requires excessive force, adjust the socket allowance before printing another part.
- [Formlabs’ snap-fit guidance](https://formlabs.com/blog/designing-3d-printed-snap-fit-enclosures/) emphasizes geometry, material behavior and tolerancing. White V5 is retained as requested; geometric clearance and capture checks do not establish elastic life or pull-off strength.

## Fit coupon and assembly

The coupon has M3 and M2 rows, each with three side-loaded nut blocks. One, two and three dots identify across-flats allowances of 0.20,0.30 and0.40 mm respectively; the two-dot block matches this enclosure. Height allowance is 0.30 mm for all. Print, wash and fully post-cure it using the intended orientation/process before committing to the full parts. Layer height does not specify the achieved XY fit tolerance.

Insert nuts in the base and cover posts, then assemble the PCB and sensor spacers. Slide the USB collar nuts into the rails from the open-base side, place the collar in its rear recess and fit the two M2 screws. Load the clamp nuts from the forward ends of the cradle rails, position the cable and tighten the slotted clamp. Do not obstruct either sensor’s inlet/outlet or the wash ports with packing material.

Use the new V4 STLs in a new PreForm job. Orient and support parts so supports do not fill nut channels, screw counterbores, wash ports, the mating lip or the Orange Pi slit. The supplied STL orientations are export orientations, not validated support layouts.

## Validation and remaining limits

- All eight structural/spacing components are valid, closed, single-solid FreeCAD shapes. The final assembly and both standalone files reopen successfully in FreeCAD’s native engine.
- All ten STL files are watertight, without non-manifold edges or unmatched triangle edges.
- All 17 actual nut envelopes and continuous insertion sweeps fit. Antirotation contact is present; nuts do not collide with each other, including the staggered pair.
- The updated top, collar and cap are valid closed solids, and their three current STLs are watertight. All eight cover nut seats were rechecked; unchanged base meshes retain their prior validation. The cap was checked against 718 retained reference solids, with the switch actuator moved through its specified travel.
- M2 screw-head envelopes fit in the collar and clamp counterbores throughout the clamp’s travel. Cover, base, collar and clamp do not intersect.
- The earlier complete fit check covers all 715 Dream V3 electronics solids. For this bridge update, the unchanged source stock was verified by SHA256 and the union feature graph was checked; both entire bridge-patch envelopes were then checked against all 718 retained electronics/accessory solids, with no new collisions. Conservative minimum enclosure side clearance remains **6.5069 mm**, meeting the 5 mm requirement.
- The only electronics intersection is the existing 14.062 mm³ overlap of the old Orange Pi reference with the preserved slit column. The user previously confirmed the physical Orange Pi sits higher and explicitly requested this slit position. That reference has deliberately not been moved by an invented offset.
- The source IPS `ips7101` solid has a pre-existing invalid geometry condition; its reference envelope is included, but the actual physical fit remains to be confirmed.
- White V5 impact performance, nut pull-out strength and final cable fit require physical testing. The design does not imply a measured strength rating.
- The FreeCAD desktop connection remained unreliable during this revision. Native FreeCAD Fillet/Part operations, file reopening and geometry checks are used; previews are rendered from the actual CAD triangles.

The previous V4 revisions are archived at `v4_support/superseded/V4-before-smooth-fillets-four-corner-vents.zip` and `v4_support/superseded/V4-before-bridge-joint-fillets.zip`. The pre-dense-vent top is archived in `v4_support/superseded/V4-before-dense-vents-switch-cap-20261124.zip`.

Detailed current top report: `v4_support/top_airflow_update/validation.json`; combined report: `v4_support/generated/validation.json`. No changes were made to the V3 deliverables.
