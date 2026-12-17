# SPDX-License-Identifier: MIT
"""Copy the committed entry.png to /output/entry.png (stdlib only; no Pillow at grading)."""
import pathlib
import shutil

SRC = pathlib.Path(__file__).resolve().parent / "entry.png"
DST = pathlib.Path("/output/entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    data = SRC.read_bytes()
    assert data[:8] == PNG_MAGIC, "entry.png is not a PNG"
    assert 0 < len(data) <= 1_048_576, "entry.png exceeds the 1 MiB gate"
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    written = DST.read_bytes()
    assert written[:8] == PNG_MAGIC, "output lost its PNG header"
    assert written == data, "output must be byte-identical to entry.png"


if __name__ == "__main__":
    main()
