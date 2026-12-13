# Stacked acrylic keyboard

Use these DXFs to quote the 64-key Terminus Est case. The switch plate, spacer rings and solid floor measure **454 × 168 mm with 6 mm corner radii**. The body is **19.58 mm** high before feet and caps (about 23.6 mm with the four-pack feet). The board drops into the four rings from above. The closest gap between the released KiCad board outline and a ring is 2.4 mm nominal. The green bottom ring frames the clear solid floor. The corner radii are in plan view, and the laser-cut sheet edges remain square in cross-section. [Case review](../../docs/wraparound-plates.html#acrylic) · [PCB fit](../../docs/wraparound-plates.html#pcb-fit) · [Underside](../../docs/wraparound-plates.html#underside) · [Keymap and printable thumb guide](../../docs/keymap.html#fit)

## Order at SendCutSend

Upload one file at a time or select all four assembly DXFs. Select millimeters, acrylic, and laser cutting. Configure three light gray rings and one green ring from the same DXF. The DXFs contain closed outlines on layer 0 at finished size. SendCutSend applies its own kerf compensation. [Upload parts](https://app.sendcutsend.com/customer#/quote) · [Acrylic stock and colors](https://sendcutsend.com/materials/acrylic/) · [Kerf policy](https://sendcutsend.com/faq/do-i-need-to-compensate-for-kerf-in-my-design/)

| File | Qty | Stock | Preview check |
|---|---:|---|---|
| [top.dxf](sendcutsend/top.dxf) | 1 | .063″ clear 0000 | 64 typing switches, one reset tool hole, eight screw holes and center USB cutout |
| [ring.dxf](sendcutsend/ring.dxf) | 3 + 1 | .118″ light gray 2124 + green 2092 | Open rear USB channel and relief for the reset switch and its wires |
| [base.dxf](sendcutsend/base.dxf) | 1 | .118″ clear 0000 | Solid floor with eight screw holes |
| [face.dxf](sendcutsend/face.dxf) | 1 | .118″ clear 0000 for a beige film backing | Full-width face, two key wells, a rear USB notch and two tool holes |
| [coupon.dxf](sendcutsend/coupon.dxf) | Optional, omit from the seven-piece build | .063″ clear 0000 | 62 × 26 mm, three openings at 19.05 mm pitch |

The one-order build uses the nominal 14.00 mm switch openings. The coupon is available for a separate fit study. The openings are 13.85, 14.00 and 14.15 mm from left to right in the DXF. Check full seating, both clips, rotation and removal. The top uses the middle size. If the thickness prevents the clips from engaging, changing only the width may leave the switch loose. Also test the full plate for flex with the populated PCB and support the hot-swap sockets during insertion.

## Stack and fasteners

1. From the desk upward, stack the clear base, one green ring, three light gray rings, the switch plate and the 3 mm face. The rings give 11.99 mm between the underside of the switch plate and the inside floor. Dry-fit the populated board, USB overmold and tactile switch before applying the film or fixing the switch in place. Tall Pico headers require a physical height check. Test the innermost and outermost caps at full travel.
2. Use eight M3 through-screws with nylon washers and nuts. Trial M3 × 25 mm with heads underneath. Check engagement, projection and clearance on actual stock. Tighten just until the sheets seat.
3. Place one adhesive rubber foot on the clean, dry underside at each corner, with centers 13 mm from both edges. The Adafruit four-pack is approximately 8 mm across and 4 mm tall. The clear 3M SJ5312 is an alternative at 12.7 × 3.5 mm. With the keyboard loaded, all four feet must touch and the screw heads must clear the desk. Push each corner and type with the USB cable connected to check for rocking and sliding. [Four-pack feet](https://www.adafruit.com/product/550) · [3M molded shapes and dimensions](https://multimedia.3m.com/mws/media/117314O/3m-bumpon-protective-products-molded-shapes-colored-and-clear.pdf)
4. Populate the 64 openings in the switch plate. SW15, SW22–23, SW32, SW39–40, SW48, SW55–57 and SW72–77 stay empty. The US QWERTY layout has dedicated base-layer arrows, two thumb Spaces and left-thumb Fn. Compare your 9009 kit against the 1U positions, including both Shifts, Caps Lock, Backspace, Enter and both Spaces.

### Optional support at empty switch sites

Try the assembled plate first. If it flexes in the middle, SW39 and SW40 are a symmetric pair under the solid center, about 31 mm either side of center. Each has a 4 mm unplated center bore. Check the installed hot-swap socket leaves that bore clear. Trial two smooth 3 mm insulating rods vertically through those bores, seated on the floor and just shy of the switch plate. Trim to the measured internal height with a small unloaded gap (start with 0.2 mm). Secure the rods upright to the floor with an acrylic-compatible foot or adhesive after the trial. The rods stop plate deflection while the PCB holes guide them laterally. Keep the rods free of socket contacts and avoid preloading the PCB. [PCB fit view](../../docs/wraparound-plates.html#pcb-fit)

## Recessed RESET and BOOTSEL

The 3 mm face rests directly on the switch plate and bridges the Pico opening. A 20 mm rear notch clears the cable. Looking from the typing position, label the **left hole BOOTSEL** and the **right hole RESET**. The left hole is centered on the Pico button. Both holes accept a blunt 2 mm insulated probe.

For RESET, solder a normally open 6 × 6 mm tactile switch (6 mm tall) to a small piece of perfboard, up to 12 × 12 mm. With USB disconnected, wire a normally open pair to Pico **RUN, pin 30**, and **GND, e.g. pin 28**. Insulate the underside joints. Fix the board face-up to the inside floor with insulating adhesive foam below the leads, centered under the right tool hole at (28, −73) mm in the model. The 20 × 19 mm pocket opens into the wiring cavity. Check electrical continuity while pressing, positive return, and clearance between the resting button and switch plate. Pressing the face by hand should leave both buttons released. [Switch dimensions](https://www.adafruit.com/product/1490) · [Board pinout](../../pcb/pinout.csv) · [Pico reset circuit](https://www.raspberrypi.com/news/how-to-add-a-reset-button-to-your-raspberry-pi-pico/)

Tap RESET to restart. For USB bootloader entry, hold BOOTSEL while plugging in USB, or hold BOOTSEL while tapping the wired RESET. There is no reset key chord. [Pico documentation](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)

## Beige finish options

- **Beige film over clear stock.** Order the clear face with the rest of the SendCutSend stack. Knife-plot opaque ORACAL 651 082 Beige using the face profile, mirroring as needed for underside application. Apply after laser cutting. Keep openings and fasteners clear. The film colors the face through the acrylic and leaves a clear edge. [ORAFOL color chart](https://www.orafol.com/en/americas/products/oracal-651-the-industry-leading-craft-vinyl)
- **Solid almond.** Have a plastics laser shop cut the same face DXF from opaque 3 mm almond cast acrylic. Use the same stock for the upper three rings if you want beige sides. Order the switch plate, green accent ring and clear floor from SendCutSend. Confirm sheet size, thickness and color against one of your 9009 modifiers. [Almond stock](https://www.orchardacrylic.com/Almond-Acrylic/)
- **One-vendor alternative.** SendCutSend lists light gray 2124 and white 2447 at 3 mm. Light gray complements the two-tone caps. Their acrylic and stock powder palettes omit beige. A metal face in a custom beige would require a separate coater and a coating allowance check for the holes. [Acrylic palette](https://sendcutsend.com/materials/acrylic/) · [Powder palette](https://sendcutsend.com/services/powder-coating/)

## Rebuild the drawings

From the repository root, run the commands below in the project Nix shell with OpenSCAD on PATH. The first command updates the switch centers from KLE. The second exports cut contours from the OpenSCAD model, validates their closure and nesting, writes millimeter DXFs and regenerates the browser profiles.

```sh
task plate:generate
uv run plate/acrylic/export.py
openscad plate/acrylic/stack.scad
```
