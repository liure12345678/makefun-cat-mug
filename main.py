"""The Cat Clearly Did Not Knock Over That Mug.

Writes the entry picture (entry.jpg, 1024x1024 JPEG) to /output/entry.png
for the make.fun judged-artifact harness. Falls back to ./output/entry.png
when /output is not writable (local runs).
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dst = os.path.join(out_dir, "entry.png")
            shutil.copyfile(SRC, dst)
            print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.png")


if __name__ == "__main__":
    main()
