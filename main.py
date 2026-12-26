#!/usr/bin/env python3
"""The Great Croissant Rescue — wordless image entry.

Offline: copies the bundled hamster.png to the output directory
(MAKEFUN_OUTPUT_DIR, default /output) as entry.png.
"""
import os
import shutil
from pathlib import Path


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate


def check_gate(path: Path) -> int:
    data = path.read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise ValueError(f"{path} is not a PNG (bad magic bytes)")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB gate")
    if len(data) == 0:
        raise ValueError(f"{path} is empty")
    return len(data)


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "hamster.png"
    size = check_gate(src)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(src, dest)
    os.chmod(dest, 0o644)
    out_size = check_gate(dest)
    assert out_size == size, "output size differs from bundled image"
    print(f"wrote {dest} ({out_size} bytes, PNG, wordless)")


if __name__ == "__main__":
    main()
