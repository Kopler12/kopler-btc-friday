# SPDX-License-Identifier: MIT
import os
from pathlib import Path

LINE = (
    "BTC $93,250 next Friday, 18 Dec: steady spot ETF inflows into thin "
    "pre-holiday liquidity lift price off firm $90k support."
)
# The call leans on patient dip-buying rather than chasing a breakout candle.


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
