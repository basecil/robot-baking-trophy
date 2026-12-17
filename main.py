"""Write the robot-baking entry image to the output directory.

The entry is one square picture: a tiny, earnest kitchen robot dusted
in flour, its chef hat slipping over one eye, proudly lifting overhead
a hilariously lopsided sourdough loaf whose golden scored half droops
into a pale collapsed half beside its head. One clean comic idea,
readable at a glance: the prouder the robot beams, the sadder the loaf
hangs. The finished 1024x1024 PNG ships in this repository as
entry.png (413,802 bytes, under the 1 MiB gate); this program copies
it byte for byte to entry.png in the output directory, so every run
writes exactly the same picture.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024  # the gate: at most 1 MiB


def png_size(path):
    """Return (width, height) from a PNG file's IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError("entry.png is not a PNG file")
    return struct.unpack(">II", header[16:24])


def main() -> None:
    # Gate guards: exactly 1024x1024, whole PNG, at most 1 MiB.
    width, height = png_size(SOURCE)
    assert (width, height) == (1024, 1024), (width, height)
    assert os.path.getsize(SOURCE) <= MAX_BYTES
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
