# terminus-est

> Resolution and a plan are better than a sword, because a man whets his own edges on them.
> > Gene Wolfe - The Citadel of the Autarch

---

## Background
Terminus Est is a ergonomic (but somewhat conventional) split keyboard tuned to my developer workflow.
I've tended to cluster my actions around vim-inpsired keybindings with discrete "leader" keys, and started to wish that my leader keys were a bit easier to hit.
Rather than using stabilizers with longer keys, I've decided to use multiple 1U keys in some places, mostly for aesthetics. However, the keymapping may change in the future.

This project was frustratingly complicated, too expensive, and ultimately worse than my perfectly fine, working keyboards. But it's worth it to build something cool.

Thanks to @dededecline for the great advice and @kh3dron for making the plate look nice when I couldn't figure out the CAD stuff.

---

## Stacked acrylic build

A 1.6 mm switch plate, a 3 mm face, four 3 mm spacer rings and a solid 3 mm base make up the seven-piece clear acrylic case. The face covers the Pico and provides recessed access to its onboard BOOTSEL button.

![Clear acrylic assembly with the PCB and 9009 keycaps](assets/case.png)

[SendCutSend order files and assembly](plate/acrylic/README.md) · [OpenSCAD model](case/case.scad) · [3D assembly STL](case/case.stl)

Open the STL to rotate the assembly on GitHub.

## Layout and switch plate

The PCB has 80 switch positions. The plate exposes 64 for split US QWERTY, with two thumb Spaces, a left-thumb Fn key and dedicated arrows. [Explore the base and Fn layers](docs/keymap.html)

![64-key base layout](assets/layout.png)

![Clear switch plate with 64 openings, eight mounting holes and a central Pico cutout](assets/plate.png)

Edit [layout/keymap.yaml](layout/keymap.yaml) to remap a switch. Each entry gives the switch number, base key and optional Fn key. Omit the third field to inherit the base key on Fn. The generator uses PCB switch positions and the electrical netlist to place each key in the firmware and browser. The `legacy_68` section is the earlier layout for comparison.

In the project Nix shell, run `task docs:generate` to regenerate the firmware map, browser data, gallery images and pinout from the checked-in sources. Open `docs/keymap.html` locally to explore both layers. Run `task artifacts:generate` after changing the mechanical design to also rebuild the manufacturing DXFs and assembly STL.

## PCB

<details>
<summary>Front, back and traces</summary>

![PCB front](assets/pcb_front.png)
![PCB back](assets/pcb_back.png)
![PCB traces](assets/pcb_traces.png)

</details>

---

## Pinout

The Pico scans six rows and twenty columns. PCB columns C10 and C11 have no GPIO connection. Within each range, pins and matrix lines pair in order.

<!-- BEGIN generated matrix pinout -->

| Matrix lines | Pico GPIOs |
|---|---|
| R0–R5 | GP10–GP15 |
| C0–C9 | GP0–GP9 |
| C12–C18 | GP16–GP22 |
| C19–C21 | GP26–GP28 |

<!-- END generated matrix pinout -->

[PCB pin assignments](pcb/pinout.csv) · [Firmware scanner](firmware/hardware.py)

---

## Built With

- [Raspberry Pi Pico](https://www.raspberrypi.com/products/raspberry-pi-pico/)
- [KLE (Keyboard Layout Editor)](http://www.keyboard-layout-editor.com/)
- [KiCad](https://www.kicad.org/)
- [Fusion 360](https://www.autodesk.com/products/fusion-360/)
- [keyboard-tools.xyz](https://keyboard-tools.xyz/)
- [kbplate (ai03)](https://kbplate.ai03.com/)
- [KMK Firmware](https://github.com/KMKfw/kmk_firmware)
- [OpenSCAD](https://openscad.org/)
