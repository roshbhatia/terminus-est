# /// script
# requires-python = ">=3.11"
# dependencies = ["ezdxf==1.4.5", "shapely==2.2.0"]
# ///
"""Export the OpenSCAD profiles as closed, millimetre-scale SendCutSend DXFs."""

import json
from math import dist
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import ezdxf
from ezdxf import units
from shapely.geometry import MultiLineString, Polygon
from shapely.ops import linemerge

ROOT = Path(__file__).resolve().parent
PARTS = {"top": 74, "ring": 9, "base": 9, "face": 13, "coupon": 4}


def export(part, contour_count, temp_dir):
    raw = temp_dir / f"{part}.dxf"
    subprocess.run(
        ["openscad", "-o", str(raw), "-D", f'part="{part}"', str(ROOT / "stack.scad")],
        check=True,
    )
    lines = [
        (tuple(e.dxf.start)[:2], tuple(e.dxf.end)[:2])
        for e in ezdxf.readfile(raw).modelspace().query("LINE")
    ]
    loops = sorted(linemerge(MultiLineString(lines)).geoms, key=lambda g: g.bounds)
    if len(loops) != contour_count or not all(loop.is_ring for loop in loops):
        raise ValueError(f"{part}: open, missing or extra cut contours")
    outside, *holes = sorted(loops, key=lambda g: Polygon(g).area, reverse=True)
    if not Polygon(outside.coords, [g.coords for g in holes]).is_valid:
        raise ValueError(f"{part}: overlapping cut contours")

    doc = ezdxf.new("R2010", units=units.MM)
    doc.header["$MEASUREMENT"] = 1
    drawing = doc.modelspace()
    preview = []
    for loop in [outside, *holes]:
        points = list(loop.coords)[:-1]
        if len(points) == 64:  # OpenSCAD tessellates the round mounting and tool holes.
            x0, y0, x1, y1 = loop.bounds
            center = (round((x0 + x1) / 2, 5), round((y0 + y1) / 2, 5))
            radius = round((x1 - x0) / 2, 3)
            if max(abs(dist(p, center) - radius) for p in points) > 0.001:
                raise ValueError(f"{part}: unexpected noncircular hole")
            drawing.add_circle(center, radius)
            preview.append([center[0], -center[1], radius])
        else:
            drawing.add_lwpolyline(points, close=True)
            preview.append([[x, -y] for x, y in points])
    doc.saveas(ROOT / "sendcutsend" / f"{part}.dxf")
    return preview


if __name__ == "__main__":
    ezdxf.options.write_fixed_meta_data_for_testing = True
    (ROOT / "sendcutsend").mkdir(exist_ok=True)
    with TemporaryDirectory() as tmp:
        profiles = {
            name: export(name, count, Path(tmp)) for name, count in PARTS.items()
        }
    # The HTML reviewer opens offline and uses the same contours as the order files.
    (ROOT / "profiles.js").write_text(
        "// Generated from stack.scad by export.py. XY in mm, Y toward the typist.\n"
        + "const acrylicProfiles = "
        + json.dumps(profiles, separators=(",", ":"))
        + ";\n"
    )
