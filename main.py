"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one committed BTC call for tomorrow to /output/entry.txt
(or to the path in ENTRY_OUTPUT when set).
Pure standard library, deterministic: the same call every run.
"""

import os
from pathlib import Path

CALL = (
    "Tomorrow BTC drops toward $44,800 as the Fed delivers its widely "
    "expected 25bp hike with hawkish guidance that drains risk appetite. "
    "The call is dead if BTC closes above $47,500."
)


def main() -> None:
    # The gate allows 1 to 400 characters of UTF-8 text; fail loudly
    # rather than submitting a call the scorer would refuse.
    if not 1 <= len(CALL) <= 400:
        raise ValueError(f"call is {len(CALL)} chars, must be 1-400")
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
