#!/usr/bin/env python3
"""
Image audit helper for the bilingual overflow workflow.

Subcommands:
    info <png>
        Print "WxH" of the image.

    frac <png> <out> <y_start> <y_end>
        Crop a horizontal slice by fraction of height (full width).
        y_start, y_end in [0.0, 1.0], y_start < y_end.

    box <png> <out> <x1> <y1> <x2> <y2>
        Crop a region by absolute pixel coordinates.

    contact <out> <png> [<png> ...]
        Build a 6-column contact sheet from the given images,
        scaled to fit within 4000x4000.

All paths must lie under /tmp/ or under the project directory
(/home/curtis/Documents/frechet48/). Anything else is refused.

Imports are limited to PIL.Image, sys, and pathlib — no subprocess,
no os.system, no network. The script does not delete or move files;
it only reads inputs and writes the named output.
"""
import sys
from pathlib import Path
from PIL import Image

ALLOWED_ROOTS = (
    Path("/tmp"),
    Path("/home/curtis/Documents/frechet48"),
)


def check_path(p):
    rp = Path(p).resolve()
    for root in ALLOWED_ROOTS:
        try:
            rp.relative_to(root.resolve())
            return rp
        except ValueError:
            continue
    sys.exit(f"refused: {p} is outside allowed roots {[str(r) for r in ALLOWED_ROOTS]}")


def cmd_info(args):
    if len(args) != 1:
        sys.exit("usage: crop.py info <png>")
    p = check_path(args[0])
    with Image.open(p) as img:
        w, h = img.size
    print(f"{w}x{h}")


def cmd_frac(args):
    if len(args) != 4:
        sys.exit("usage: crop.py frac <png> <out> <y_start> <y_end>")
    src = check_path(args[0])
    dst = check_path(args[1])
    y_start = float(args[2])
    y_end = float(args[3])
    if not (0.0 <= y_start < y_end <= 1.0):
        sys.exit(f"invalid range: {y_start}..{y_end}")
    with Image.open(src) as img:
        w, h = img.size
        img.crop((0, int(h * y_start), w, int(h * y_end))).save(dst)


def cmd_box(args):
    if len(args) != 6:
        sys.exit("usage: crop.py box <png> <out> <x1> <y1> <x2> <y2>")
    src = check_path(args[0])
    dst = check_path(args[1])
    x1, y1, x2, y2 = (int(a) for a in args[2:6])
    if not (x1 < x2 and y1 < y2):
        sys.exit(f"invalid box: ({x1},{y1})..({x2},{y2})")
    with Image.open(src) as img:
        img.crop((x1, y1, x2, y2)).save(dst)


def cmd_contact(args):
    if len(args) < 2:
        sys.exit("usage: crop.py contact <out> <png> [<png> ...]")
    dst = check_path(args[0])
    srcs = [check_path(a) for a in args[1:]]
    imgs = [Image.open(s) for s in srcs]
    try:
        w, h = imgs[0].size
        cols = 6
        rows = (len(imgs) + cols - 1) // cols
        sheet = Image.new("RGB", (w * cols, h * rows), "white")
        for i, img in enumerate(imgs):
            sheet.paste(img, ((i % cols) * w, (i // cols) * h))
        sheet.thumbnail((4000, 4000))
        sheet.save(dst)
    finally:
        for img in imgs:
            img.close()


COMMANDS = {
    "info": cmd_info,
    "frac": cmd_frac,
    "box": cmd_box,
    "contact": cmd_contact,
}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit(__doc__)
    COMMANDS[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
