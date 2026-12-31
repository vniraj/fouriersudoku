"""Copy a Unity WebGL build into the site.

    python update_game.py path/to/webgl_build

GitHub Pages cannot serve Unity's compressed files correctly, so they are
unpacked here. Brotli builds need `pip install brotli`.
"""
import gzip
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit(__doc__)
build = Path(sys.argv[1]) / "Build"
target = Path(__file__).resolve().parent / "static" / "game"

files = {}
for part in ("loader.js", "framework.js", "data", "wasm"):
    found = [p for end in ("", ".br", ".gz") for p in build.glob(f"*.{part}{end}")]
    if len(found) != 1:
        sys.exit(f"Expected one {part} file in {build}, found {len(found)}")
    content = found[0].read_bytes()
    if found[0].suffix == ".br":
        import brotli
        content = brotli.decompress(content)
    elif found[0].suffix == ".gz":
        content = gzip.decompress(content)
    files[part] = content

target.mkdir(parents=True, exist_ok=True)
for part, content in files.items():
    (target / f"fourier-sudoku.{part}").write_bytes(content)
    print(f"{part}: {len(content) / 1e6:.1f} MB")
