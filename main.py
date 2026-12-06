import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "poster.jpg"
    if not source.is_file():
        source = Path("/bot/poster.jpg")
    data = source.read_bytes()
    if len(data) > 1024 * 1024:
        raise ValueError("poster exceeds 1 MiB")
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("poster is not a JPEG")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
