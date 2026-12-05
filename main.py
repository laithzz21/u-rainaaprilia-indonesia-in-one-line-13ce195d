"""Emit one validated line about Indonesia; no network access is used.

Checks run before writing, and the result is read back afterwards so a
short or altered file can never pass unnoticed.
"""
from __future__ import annotations

import os, sys, unicodedata
from pathlib import Path

ENTRY = (
    "Eat smoky rendang with your hands in Padang, dive with mantas off Komodo's pink sand, "
    "watch dawn set Bromo's volcanoes gold, then let a Yogyakarta stranger turn directions "
    "into dinner \u2014 Indonesia isn't a trip you take, it's another life you get to live."
)
MAX_CHARACTERS_INCLUDING_NEWLINE = 280
ENTRY_FILENAME = "entry.txt"
UNWANTED_CATEGORIES = frozenset({"Cc", "Cf", "Cs", "Zl", "Zp"})

class EntryProblem(ValueError):
    """Raised when the entry text breaks one of the contest rules."""

def require_some_text(text: str) -> None:
    """Reject an entry that is missing or made only of spaces."""
    if not text.strip():
        raise EntryProblem("the entry holds no actual words to write")


def require_a_single_line(text: str) -> None:
    """Reject every character that would split the entry across lines."""
    for marker in ("\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85"):
        if marker in text:
            raise EntryProblem(f"the entry must stay on one line; found {marker!r} in it")


def require_clean_edges(text: str) -> None:
    """Reject padding at either end and doubled spaces between words."""
    if text != text.strip():
        raise EntryProblem("the entry has stray whitespace at one of its ends")
    if "  " in text:
        raise EntryProblem("the entry contains a doubled space between words")

def require_visible_characters(text: str) -> None:
    """Reject control, formatting, surrogate, and separator characters."""
    for position, character in enumerate(text):
        category = unicodedata.category(character)
        if category in UNWANTED_CATEGORIES or not character.isprintable():
            raise EntryProblem(
                f"character {position} ({character!r}) is not printable text ({category})"
            )
        if character == "\t":
            raise EntryProblem("tabs are not allowed inside the entry")

def require_room_for_the_newline(text: str) -> None:
    """Check the cap against the text plus its one trailing newline."""
    total = len(text) + 1
    if total > MAX_CHARACTERS_INCLUDING_NEWLINE:
        raise EntryProblem(f"{total} characters with newline exceeds the {MAX_CHARACTERS_INCLUDING_NEWLINE} cap")


def validate_entry(text: str) -> None:
    """Run every rule in turn, stopping at the first one that fails."""
    for check in (require_some_text, require_a_single_line, require_clean_edges,
                  require_visible_characters, require_room_for_the_newline):
        check(text)


def build_payload(text: str) -> bytes:
    """Encode as UTF-8 with one trailing newline, verifying the round trip."""
    payload = (text + "\n").encode("utf-8")
    if payload.decode("utf-8") != text + "\n":
        raise EntryProblem("the entry did not survive UTF-8 encoding intact")
    return payload


def interpret_output_setting(raw_value: str) -> Path:
    """Decide whether MAKEFUN_OUTPUT names a file or a folder."""
    candidate = Path(raw_value).expanduser()
    if candidate.is_dir() or (not candidate.exists() and not candidate.suffix):
        return candidate / ENTRY_FILENAME
    return candidate


def resolve_destination() -> Path:
    """Pick the output path, preferring the explicit environment hints."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        folder = Path(output_dir).expanduser()
        if folder.exists() and not folder.is_dir():
            raise EntryProblem(f"MAKEFUN_OUTPUT_DIR points at a file, not a folder: {folder}")
        return folder / ENTRY_FILENAME
    output_setting = os.environ.get("MAKEFUN_OUTPUT", "").strip()
    if output_setting:
        return interpret_output_setting(output_setting)
    if Path("/output").is_dir():
        return Path("/output") / ENTRY_FILENAME
    return Path.cwd() / "output" / ENTRY_FILENAME

def write_then_verify(destination: Path, payload: bytes) -> None:
    """Write via a flushed staging file, swap it in, then compare on disk."""
    if destination.parent.exists() and not destination.parent.is_dir():
        raise EntryProblem(f"the output parent is not a folder: {destination.parent}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = destination.with_name(destination.name + ".part")
    try:
        with staging.open("wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(staging, destination)
    finally:
        if staging.exists():
            staging.unlink()
    written = destination.read_bytes()
    if written != payload:
        raise EntryProblem(f"read-back mismatch at {destination}: {len(written)} bytes, expected {len(payload)}")
    if not written.endswith(b"\n") or written.endswith(b"\n\n"):
        raise EntryProblem("the written file must end with exactly one newline")


def main(arguments: list[str]) -> int:
    """Validate the entry, write it out, and report where it landed."""
    if arguments:
        print("this program takes no command-line arguments", file=sys.stderr)
        return 2
    try:
        validate_entry(ENTRY)
        destination = resolve_destination()
        if destination.is_dir():
            raise EntryProblem(f"the destination is a folder, not a file: {destination}")
        write_then_verify(destination, build_payload(ENTRY))
    except (EntryProblem, OSError) as problem:
        print(f"could not produce the entry: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY) + 1} characters to {destination}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
