#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint — entry.

Copies the prepared picture (entry.png, beside this script)
to the make.fun output directory as entry.png.
Python 3.13 standard library only; no network, no randomness.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, out_dir / "entry.png")
print(f"wrote {out_dir / 'entry.png'}")
# Entry: focused Shiba Inu barista pouring latte art, 1024x1024 PNG,
# 704,410 bytes — deterministic binary copy.
