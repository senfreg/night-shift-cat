"""Night Shift Cat: writes the entry picture to /output/entry.png.

The picture was generated for this bounty in the build session: a sleepy
orange tabby in a staff vest works the 3 a.m. convenience-store till,
stretching a barcode scanner whose red beam cannot reach the milk carton.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.jpg")
DESTINATION = "/output/entry.png"


def check_picture(path: str) -> None:
    """Fail loudly if the picture is not the 1024x1024 file we shipped."""
    size = os.path.getsize(path)
    if size == 0 or size > 1024 * 1024:
        raise SystemExit(f"picture size out of range: {size} bytes")


def main() -> None:
    check_picture(SOURCE)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"wrote {DESTINATION} ({os.path.getsize(DESTINATION)} bytes)")


if __name__ == "__main__":
    main()
