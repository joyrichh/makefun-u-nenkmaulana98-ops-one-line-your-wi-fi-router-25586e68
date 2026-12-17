#!/usr/bin/env python3
"""Your Wi-Fi router finally confesses - one deadpan line.

It does not crash, it clocks out: a labour confession with a specific
grudge (14 devices streaming, blamed for buffering) and a fake-reboot
punchline, readable in two seconds flat.
"""
import os
from pathlib import Path

GATE_MAX_CHARS = 280
LINE = (
    "Confession: I don't crash at midnight, I clock out - one more "
    '"why is it buffering" while 14 devices stream and I fake my '
    "own reboot."
)


def build_entry_text() -> str:
    return LINE + "\n"


def check_gate(payload: str) -> None:
    assert payload.count("\n") == 1 and payload.strip(), "one line only"
    assert payload.isascii(), "plain ASCII"
    assert "clock out" in payload and "reboot" in payload
    assert 1 <= len(payload) <= GATE_MAX_CHARS, len(payload)


def deliver() -> Path:
    payload = build_entry_text()
    check_gate(payload)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
