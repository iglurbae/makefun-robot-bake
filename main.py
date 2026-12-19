"""Write the entry picture to /output/entry.png.

The picture (v3, "Held High on One Foot"): a tiny flour-dusted kitchen
robot, flour handprint on its cheek and oversized chef hat slipping
sideways, holds a hilariously lopsided steaming sourdough loaf bigger
than itself high like a trophy, counterbalancing on one foot on a wooden
counter, the other foot kicked up, one eye squinting with pride, flour
footprints trailing behind it, against a clean warm background.
"""
import os
import shutil
import stat

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "picture.jpg")
    if not os.path.isfile(src):
        raise SystemExit(f"missing entry picture: {src}")
    size = os.path.getsize(src)
    if size > 1_048_576:
        raise SystemExit(f"entry picture over 1 MiB gate: {size} bytes")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
