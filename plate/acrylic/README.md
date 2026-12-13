# Stacked acrylic keyboard

Use these DXFs to quote the 67-key Terminus Est case. The switch plate, spacer rings and solid floor measure **454 × 168 mm with 6 mm corner radii**. The body is **16.59 mm** high before feet, caps and the rear button guard. The board drops into the four rings from above. The closest gap between the released KiCad board outline and a ring is 2.4 mm nominal. The green bottom ring frames the clear solid floor. The corner radii are in plan view, and the laser-cut sheet edges remain square in cross-section. [Case review](../../docs/wraparound-plates.html#acrylic) · [PCB fit](../../docs/wraparound-plates.html#pcb-fit) · [Underside](../../docs/wraparound-plates.html#underside) · [Keymap and printable thumb guide](../../docs/keymap.html#fit)

## Order at SendCutSend

Upload one file at a time or select all four assembly DXFs. Select millimeters, acrylic, and laser cutting. Set the quantity for the ring to four. The DXFs contain closed outlines on layer 0 at finished size. SendCutSend applies its own kerf compensation. [Upload parts](https://app.sendcutsend.com/customer#/quote) · [Acrylic stock and colors](https://sendcutsend.com/materials/acrylic/) · [Kerf policy](https://sendcutsend.com/faq/do-i-need-to-compensate-for-kerf-in-my-design/)

| File | Qty | Stock | Preview check |
|---|---:|---|---|
| [top.dxf](sendcutsend/top.dxf) | 1 | .063″ clear 0000 | 67 typing switches, one rear service switch, eight screw holes and center USB cutout |
| [ring.dxf](sendcutsend/ring.dxf) | 4 | .118″ green 2092 | Open rear USB channel and relief for the reset switch and its wires |
| [base.dxf](sendcutsend/base.dxf) | 1 | .118″ clear 0000 | Solid floor with eight screw holes |
| [guard.dxf](sendcutsend/guard.dxf) | 1 | .118″ opaque black 2025 | 112 × 79 mm, two M3 holes and two tool holes |
| [coupon.dxf](sendcutsend/coupon.dxf) | 1 for fit testing | .063″ clear 0000 | 62 × 26 mm, three openings at 19.05 mm pitch |

Order the coupon first if the fit of this stock with your Glorious Panda switches is unknown. The openings are 13.85, 14.00 and 14.15 mm from left to right in the DXF. Check full seating, both clips, rotation and removal. The top uses the middle size. If the thickness prevents the clips from engaging, changing only the width may leave the switch loose. Also test the full plate for flex with the populated PCB and support the hot-swap sockets during insertion.

## Stack and fasteners

1. From the desk upward, stack the base, four identical rings and the switch plate. All four rear channels face the Pico. The rings provide 11.99 mm from the underside of the switch plate to the inside floor. Confirm the actual clearance below the sockets and above the Pico with the selected switches seated.
2. Use eight M3 fastening positions. At the six ordinary positions, dry-fit M3 × 25 mm machine screws, washers and nuts. At the two rear guard positions use a **10 mm female–female M3 spacer** above the switch plate, a screw from the base and a separate short screw through the guard. Check thread engagement and bottoming against the actual spacer and measured stock. Use nylon washers and four adhesive rubber feet near the corners of the clear base. Choose the lowest feet that clear the fastener heads. The eight screws clamp the switch plate directly. A perimeter gasket would add height while leaving that rigid connection in place. Tighten only until the stack is seated.
3. Omit switches at SW64–66 and SW71–80. Fit Space at SW67/SW70 and Fn at SW68/SW69. Try the reach guide at 100% print scale before committing to the full plate. Confirm neutral wrist position at typing height with caps and feet fitted.

## Guarded reset and BOOTSEL

Install one extra **normally open, capless MX switch** in the isolated square behind the typing area. This switch is separate from the 80 matrix sockets. With USB disconnected, wire its two contacts to Pico **RUN, pin 30**, and **GND, e.g. pin 28**. Insulate the joints and route the leads through the relief into the cavity. The existing carrier lists RUN as unconnected, so fitting the mechanical switch alone cannot reset the Pico. [Board pinout](../../pcb/pinout.csv) · [Raspberry Pi reset circuit](https://www.raspberrypi.com/news/how-to-add-a-reset-button-to-your-raspberry-pi-pico/)

Install the opaque cover above the USB end with its narrow tongue extending forward over the full Pico. It clears the adjacent 19.05 mm key envelopes by 4.4 mm in plan view. Looking down from the typing position, label the **left hole BOOTSEL** and the **right hole RESET**. The two 3.2 mm holes take a blunt 2 mm insulated probe. BOOTSEL is located from the Pico footprint's switch outline. Confirm alignment on the installed module, verify tool access with the USB cable plugged in, and verify that pressing the guard with a finger does not operate either switch.

- For a normal restart, press and release RESET with the probe. No keyboard chord performs this operation.
- For bootloader entry, disconnect USB, hold BOOTSEL through the left hole, reconnect USB and release. With the reset switch wired, hold BOOTSEL, tap RESET, then release BOOTSEL. [Pico bootloader instructions](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)

## Rebuild the drawings

From the repository root, run the commands below in the project Nix shell with OpenSCAD on PATH. The first command updates the switch centers from KLE. The second exports cut contours from the OpenSCAD model, validates their closure and nesting, writes millimeter DXFs and regenerates the browser profiles.

```sh
task plate:generate
uv run plate/acrylic/export.py
openscad plate/acrylic/stack.scad
```
