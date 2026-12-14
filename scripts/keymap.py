# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml==6.0.3"]
# ///
"""Compile the switch assignments for CircuitPython and the offline keymap page."""

import csv
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PCB = ROOT / "pcb/manufacturing"
PITCH = 19.05
# KiCad placement coordinates of the KLE origin, in millimetres.
ORIGIN = (102.4817, 144.6067)
LEGENDS = {
    "ESC": "Esc",
    "TAB": "Tab",
    "CAPS": "Caps",
    "BSPC": "Bksp",
    "DEL": "Del",
    "ENT": "Enter",
    "SPC": "Space",
    "MO(1)": "Fn",
    "NO": "Off",
    "RESET": "Reset",
    "LCTL": "Ctrl",
    "LSFT": "Shift",
    "RSFT": "Shift",
    "LGUI": "Cmd",
    "RGUI": "Cmd",
    "LALT": "Opt",
    "RALT": "Opt",
    "UP": "↑",
    "DOWN": "↓",
    "LEFT": "←",
    "RGHT": "→",
    "GRV": "`",
    "MINS": "−",
    "EQL": "=",
    "LBRC": "[",
    "RBRC": "]",
    "BSLS": "\\",
    "SCLN": ";",
    "QUOT": "'",
    "COMM": ",",
    "DOT": ".",
    "SLSH": "/",
    "HOME": "Home",
    "END": "End",
    "PGUP": "PgUp",
    "PGDN": "PgDn",
    "MJ_TOGGLE": "Jiggler",
    "MPLY": "Play / pause",
    "MNXT": "Next",
    "MPRV": "Prev",
    "MUTE": "Mute",
    "VOLU": "Vol +",
    "VOLD": "Vol −",
    **{f"N{i}": str(i) for i in range(10)},
}


def switches():
    """Join each placed switch to its column and diode row in the PCB netlist."""
    ipc = (PCB / "netlist.ipc").read_text()
    pins = {
        (ref, pad): net
        for net, ref, pad in re.findall(
            r"^327(\S+)\s+((?:SW|D)\d+)\s+-(\d+)\s", ipc, re.M
        )
    }
    diode_rows = {
        net: int(pins[ref, "1"].removeprefix("ROW"))
        for (ref, pad), net in pins.items()
        if ref.startswith("D") and pad == "2"
    }
    result = {}
    with (PCB / "positions.csv").open() as f:
        for part in csv.DictReader(f):
            ref = part["Designator"]
            if ref.startswith("SW"):
                x = (float(part["Mid X"]) - ORIGIN[0]) / PITCH
                y = (-float(part["Mid Y"]) - ORIGIN[1]) / PITCH
                result[ref] = (
                    round(x, 4),
                    round(y, 4),
                    diode_rows[pins[ref, "2"]],
                    int(pins[ref, "1"].removeprefix("COL")),
                )
    return dict(sorted(result.items(), key=lambda item: int(item[0][2:])))


def assignments(positions, layout="keys"):
    source = yaml.load(
        (ROOT / "layout/keymap.yaml").read_text(), Loader=yaml.BaseLoader
    )
    result = {}
    for entry in source[layout]:
        if not isinstance(entry, list) or len(entry) not in (2, 3):
            raise ValueError(f"Expected [switch, base, optional Fn], got {entry!r}")
        ref, base, *fn = entry
        if ref not in positions or ref in result:
            raise ValueError(f"Unknown or repeated PCB switch: {ref}")
        codes = (base, fn[0] if fn else "TRNS")
        for code in codes:
            if not re.fullmatch(r"[A-Z][A-Z0-9_]*|MO\(1\)", code):
                raise ValueError(f"{ref}: invalid KMK key name {code!r}")
        result[ref] = codes
    return result


def firmware(positions, keys):
    # C10 and C11 are absent from the physical scanner.
    columns = [*range(10), *range(12, 22)]
    matrix = {(row, col): ref for ref, (_, _, row, col) in positions.items()}
    if len(matrix) != len(positions) or any(
        r not in range(6) or c not in columns for r, c in matrix
    ):
        raise ValueError("PCB positions do not fit the scanner matrix")
    lines = [
        "# Generated from layout/keymap.yaml by task keymap:generate.",
        "from kmk.keys import KC",
        "",
        "",
        "def build_keymap():",
    ]
    for index, layer in enumerate(("base", "fn")):
        lines.append(f"    {layer} = [")
        for row in range(6):
            lines.extend([f"        # R{row}", "        ["])
            for col in columns:
                ref = matrix.get((row, col))
                code = keys.get(ref, ("NO", "NO"))[index]
                comment = f"C{col}, {ref}" if ref else f"C{col}"
                lines.append(f"            KC.{code},  # {comment}")
            lines.append("        ],")
        lines.append("    ]")
    lines.append(
        "    return [[key for row in layer for key in row] for layer in (base, fn)]"
    )
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    positions = switches()
    keys = assignments(positions)
    (ROOT / "firmware/keymap.py").write_text(firmware(positions, keys))

    def browser_rows(mapping, include_covered):
        rows = []
        for ref, (x, y, row, col) in positions.items():
            if include_covered or ref in mapping:
                codes = mapping.get(ref, ("NO", "NO"))
                rows.append([x, y, int(ref[2:]), row, col, *codes, ref not in mapping])
        return "[\n" + ",\n".join("  " + json.dumps(row) for row in rows) + "\n]"

    legacy = assignments(positions, "legacy_68")
    (ROOT / "docs/keymap-data.js").write_text(
        "// Generated by task keymap:generate from the PCB and layout/keymap.yaml.\n"
        + "const allSockets = "
        + browser_rows(keys, True)
        + ";\n"
        + "const legacySockets = "
        + browser_rows(legacy, False)
        + ";\n"
        + "const labels = "
        + json.dumps(LEGENDS, ensure_ascii=False, indent=2)
        + ";\n"
    )
