"""Write the deterministic Wi-Fi excuse for make.fun."""

import os
from pathlib import Path


ENTRY = (
    "I dropped because you factory-reset me with a paperclip. "
    "I don't remember you, but apparently we have 23 devices together."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
