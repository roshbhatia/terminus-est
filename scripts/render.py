# /// script
# requires-python = ">=3.11"
# dependencies = ["ezdxf==1.4.5", "pyyaml==6.0.3", "pillow==11.3.0"]
# ///
"""Render the README illustrations from the order drawings and keyboard map."""

import base64
import csv
import io
import math
import subprocess
from itertools import groupby
from xml.sax.saxutils import escape

import ezdxf
from ezdxf import units
from PIL import Image, ImageDraw

from keymap import LEGENDS, PITCH, ROOT, assignments, switches

STOCK = ROOT / "plate/acrylic/sendcutsend"
PLAN = (-235, -95, 470, 184)


def cut_profile(name):
    doc = ezdxf.readfile(STOCK / f"{name}.dxf")
    if doc.units != units.MM:
        raise ValueError(f"{name}: expected millimeters")
    paths, switches = [], []
    for entity in doc.modelspace():
        if entity.dxftype() == "CIRCLE":
            x, y, _ = entity.dxf.center
            r = entity.dxf.radius
            paths.append(f"M{x-r},{-y}a{r},{r} 0 1 0 {2*r},0a{r},{r} 0 1 0 {-2*r},0Z")
        elif entity.dxftype() == "LWPOLYLINE" and entity.closed:
            points = [(x, -y) for x, y in entity.get_points("xy")]
            paths.append("M" + "L".join(f"{x},{y}" for x, y in points) + "Z")
            if name == "top" and len(points) == 4:
                switches.append(tuple(sum(axis) / 4 for axis in zip(*points)))
        else:
            raise ValueError(f"{name}: unsupported cut contour {entity.dxftype()}")
    return "".join(paths), switches


def save(name, bounds, content):
    x, y, w, h = bounds
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" '
        f'width="1440" height="{round(1440*h/w)}">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f6f5f0"/>'
        + content
        + "</svg>"
    )
    result = subprocess.run(
        ["rsvg-convert"], input=svg.encode(), capture_output=True, check=True
    )
    (ROOT / "assets" / f"{name}.png").write_bytes(result.stdout)


def gallery():
    profiles = {}
    for part in ("base", "ring", "top", "face"):
        profiles[part], centers = cut_profile(part)
        if part == "top":
            cut_centers = centers

    def sheet(part, fill, opacity=1):
        return (
            f'<path d="{profiles[part]}" fill="{fill}" fill-opacity="{opacity}" '
            'fill-rule="evenodd" stroke="#6d8383" stroke-width=".38"/>'
        )

    # DXF +Y points away from the typist. cut_profile flips it once for both plans.
    save("plate", PLAN, sheet("top", "#dce7e6"))
    positions = switches()
    keys = assignments(positions)
    caps = []
    for ref, (base, _) in keys.items():
        u, v, _, _ = positions[ref]
        x, y = u * PITCH - 192.881257, v * PITCH - 47.486226
        matches = [c for c in cut_centers if math.dist((x, y), c) < 0.01]
        if len(matches) != 1:
            raise ValueError(f"{ref}: expected one aperture at ({x}, {y})")
        cut_centers.remove(matches[0])
        label = escape(LEGENDS.get(base, base))
        tint = {"ESC": "#cba399", "ENT": "#b3bda9"}.get(base, "#f5f0e5")
        caps.append(
            f'<g transform="translate({x} {y})">'
            f'<rect x="-9" y="-9" width="18" height="18" rx="1.3" '
            f'fill="{tint}" stroke="#918b80" stroke-width=".4"/>'
            f'<text y="1.75" text-anchor="middle" font-weight="600" font-family="sans-serif" '
            f'font-size="{min(5.2, 26/max(1,len(label))):.2f}" fill="#282b28">{label}</text></g>'
        )
    if cut_centers:
        raise ValueError(f"{len(cut_centers)} plate openings have no YAML entry")
    save("layout", (PLAN[0], -63, PLAN[2], 126), "".join(caps))

    # Side elevation comes from sheet thickness; only the assembly is projected.
    def plane(z, drawing):
        return f'<g transform="matrix(1 0 .18 .65 0 {-z:.4f})">{drawing}</g>'

    layers = []
    floor_z = -1.6002 - 5 * 2.9972
    z = floor_z
    for part in ["base", "ring", "ring", "ring", "ring", "top", "face"]:
        if part == "top":
            layers.append(plane(-5, pcb_image()))
        layers.append(plane(z, sheet(part, "#b8d2d3", 0.19)))
        z += 1.6002 if part == "top" else 2.9972
        layers.append(plane(z, sheet(part, "#dfeded", 0.24)))

    for ref in sorted(keys, key=lambda ref: positions[ref][1]):
        u, v, _, _ = positions[ref]
        x, y = u * PITCH - 192.881257, v * PITCH - 47.486226
        code = keys[ref][0]
        tint = {"ESC": "#cba399", "ENT": "#b3bda9"}.get(code, "#eee7d8")
        # The smaller top and shaded skirt show the 1U caps above the face.
        cap = (
            f'<g transform="translate({x + .18*y:.3f} {.65*y:.3f})">'
            '<path d="M-10,-10 L7.2,-10 L10,-.2 L-7.2,-.2Z" fill="#b9ad98" stroke="#8f887a" stroke-width=".32"/>'
            f'<path d="M-8.2,-14.5 L5.3,-14.5 L7.5,-5.6 L-6,-5.6Z" fill="{tint}" stroke="#968f80" stroke-width=".32"/>'
            '<path d="M-6,-5.6 L7.5,-5.6 L10,-.2 L-7.2,-.2Z" fill="#c8bdab"/>'
            '<path d="M5.3,-14.5 L7.5,-5.6 L10,-.2 L7.2,-10Z" fill="#aaa08f"/></g>'
        )
        layers.append(cap)
    save("case", (-254, -72, 508, 153), "".join(layers))


def pcb_image():
    # Remove the CAD screenshot's uniform exterior before placing it at PCB scale.
    with Image.open(ROOT / "assets/pcb_front.png") as source:
        pcb = source.convert("RGBA")
    ImageDraw.floodfill(pcb, (0, 0), (0, 0, 0, 0))
    pcb = pcb.crop(pcb.getbbox())
    data = io.BytesIO()
    pcb.save(data, format="PNG")
    uri = base64.b64encode(data.getvalue()).decode("ascii")
    return (
        f'<image x="-216.985" y="-62.345" width="433.97" height="124.69" '
        f'preserveAspectRatio="none" href="data:image/png;base64,{uri}"/>'
    )


def pinout():
    # Group only consecutive matrix lines on consecutive GPIOs.
    with (ROOT / "pcb/pinout.csv").open() as f:
        pins = list(csv.DictReader(f))
    lines = ["| Matrix lines | Pico GPIOs |", "|---|---|"]
    for role, prefix in [("ROW", "R"), ("COL", "C")]:
        assigned = sorted(
            (int(p["Assignment"].removeprefix(role)), int(p["Type"][2:]))
            for p in pins
            if p["Assignment"].startswith(role)
        )
        for _, group in groupby(
            enumerate(assigned), lambda v: (v[1][0] - v[0], v[1][1] - v[0])
        ):
            members = [pair for _, pair in group]
            first, last = members[0], members[-1]
            lines.append(
                f"| {prefix}{first[0]}–{prefix}{last[0]} | GP{first[1]}–GP{last[1]} |"
            )
    readme = ROOT / "README.md"
    start, end = (
        "<!-- BEGIN generated matrix pinout -->",
        "<!-- END generated matrix pinout -->",
    )
    before, section = readme.read_text().split(start)
    _, after = section.split(end)
    readme.write_text(before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after)


if __name__ == "__main__":
    gallery()
    pinout()
