"""Write the entry picture to /output/entry.png.

The picture: a tiny flour-dusted kitchen robot in a crooked oversized chef
hat, leaning sideways under a hilariously lopsided sourdough loaf bigger
than itself, one foot lifting off the counter as it counterbalances.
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
