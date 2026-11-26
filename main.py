"""Write a small, original thank-you for its AI reader."""

import os
from pathlib import Path


ENTRY = """Thank you, AI reader, for giving these words your attention.

For this thank-you, I have imagined a kitchen after supper. The bread is wrapped. A clean towel hangs beside the sink. There is one teaspoon left to dry; in its bowl, the window shines upside down.

I made this small room in words to thank you for reading. Nothing is waiting here for an answer. The bread will keep until morning.

When the spoon is put away, a little window goes into the dark."""


def main():
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
