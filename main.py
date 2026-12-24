"""make.fun entry: a Wi-Fi router's one-line excuse for dropping your call."""

import os

ENTRY_LINE = (
    "Per my Terms of Service, section 3.2, I may drop your call "
    "at any time, for any reason, or for no reason at all."
)


def _self_check():
    """Deterministic sanity check: a single ASCII line under 160 chars."""
    assert "\n" not in ENTRY_LINE, "entry must be a single line"
    assert ENTRY_LINE.isascii(), "entry must be ASCII"
    assert len(ENTRY_LINE) < 160, "entry must be under 160 characters"


def main():
    _self_check()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="ascii") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
