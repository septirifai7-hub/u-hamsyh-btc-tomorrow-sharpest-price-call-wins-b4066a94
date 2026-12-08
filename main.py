"""BTC Tomorrow entry: one sharp price call with catalyst and invalidation."""

import os
from pathlib import Path

ENTRY = "BTC grinds up to $48,900 tomorrow as short-covering squeezes late shorts toward the $49,000 magnet after holding above $47,000; the call dies below $46,200."


def main() -> None:
    assert 1 <= len(ENTRY) <= 400
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
