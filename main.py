"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to /output/entry.txt.
Pure standard library, deterministic, no network, no randomness.
"""

from pathlib import Path

PITCH = (
    "PRINTER ($JAM): the only asset guaranteed to stop working "
    "exactly when you need it most \u2014 now with 0% uptime and "
    "100% confidence."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 160, "pitch must be 1-160 chars"
    assert PITCH.strip(), "pitch must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
