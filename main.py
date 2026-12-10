"""BTC Tomorrow: The Sharpest One-Line Call.

Reads the single BTC/USD call stored beside this program, validates it
against the 160-character gate, and writes it to /output/entry.txt.
"""

from pathlib import Path

ENTRY_PATH = Path(__file__).with_name("entry.txt")
OUTPUT_PATH = Path("/output/entry.txt")
LIMIT = 160


def read_call() -> str:
    raw = ENTRY_PATH.read_text(encoding="utf-8")
    return " ".join(raw.split())


def validate(call: str) -> str:
    if not call:
        raise ValueError("call is empty")
    if len(call) > LIMIT:
        raise ValueError(f"call is {len(call)} chars, over the {LIMIT} limit")
    if not call.endswith("."):
        raise ValueError("call must end as a complete sentence")
    if any(ord(ch) < 32 for ch in call):
        raise ValueError("call holds a control character")
    if call.count(". ") > 0:
        raise ValueError("call must be a single sentence")
    return call


def deliver(call: str) -> Path:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(call, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    call = validate(read_call())
    deliver(call)
    print(call)


if __name__ == "__main__":
    main()
