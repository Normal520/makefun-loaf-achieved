"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

A tiny earnest kitchen robot has clearly lost a fight with a bag of
flour: its apron and face are dusted white, one glowing eye squints
with pride, and both arms hoist a hilariously lopsided sourdough loaf
that leans and sags like it might slide right off the board. Warm,
uncluttered kitchen, hopeful face and sagging loaf dead centre, no
text — charm first, comedy second, clarity always.

Running this file copies the bundled entry.png to /output/entry.png.
"""

import os
import shutil


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # gate: entry.png must stay at or under 1 MiB


def _check_png(path: str) -> int:
    """Fail loudly if the bundled image is not a PNG within the size gate."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as fh:
        if fh.read(len(PNG_MAGIC)) != PNG_MAGIC:
            raise ValueError("entry.png does not start with a PNG signature")
    return size


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(f"bundled image missing: {src}")
    size = _check_png(src)
    os.makedirs("/output", exist_ok=True)
    dst = os.path.join("/output", "entry.png")
    # Copy via a temp name in the same directory so /output/entry.png is
    # never left half-written if the run is interrupted, then make the
    # result world-readable before the atomic rename into place.
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
