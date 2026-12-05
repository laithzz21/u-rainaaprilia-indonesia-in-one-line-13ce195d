#!/usr/bin/env python3
"""Write the one-line entry for this make.fun competition."""

import os
import unicodedata
from pathlib import Path

ENTRY = "Eat smoky rendang with your hands in Padang, dive with mantas off Komodo's pink sand, watch dawn set Bromo's volcanoes gold, then let a Yogyakarta stranger turn directions into dinner — Indonesia isn't a trip you take, it's another life you get to live."
MAX_CHARS = 280


def validate(text: str) -> None:
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(unicodedata.category(ch) in {"Cc", "Cf", "Cs"} for ch in text):
        raise ValueError("entry must not contain control or format characters")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    if len(text.splitlines()) != 1:
        raise ValueError("entry must contain exactly one line")
    if len(text) + 1 > MAX_CHARS:
        raise ValueError("entry plus trailing newline exceeds length cap")


def output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir).expanduser() / "entry.txt"
    output = os.environ.get("MAKEFUN_OUTPUT")
    if output:
        path = Path(output).expanduser()
        if path.suffix == ".txt" and not path.is_dir():
            return path
        if path.is_dir() or output.endswith((os.sep, "/")):
            return path / "entry.txt"
        return path
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> None:
    validate(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    decoded = payload.decode("utf-8")
    assert decoded == ENTRY + "\n"
    assert decoded.endswith("\n") and not decoded.endswith("\n\n")
    assert decoded.count("\n") == 1
    assert len(decoded) <= MAX_CHARS
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)
    written = destination.read_bytes()
    assert written == payload, "written entry does not match expected bytes"


if __name__ == "__main__":
    main()
