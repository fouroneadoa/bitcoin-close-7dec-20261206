"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one short text to /output/entry.txt: exactly one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December 2026,
plus one sentence of concrete reasoning naming the level and flow behind
that number. Standard library only; no network, no wall-clock reads.
"""

import os
import re

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $45,512 \u2014 the $45,500 December 4 close "
    "is reclaimed after the flush to $40,833 washed out $2.18 billion in "
    "longs and thin weekend books let short-covering carry price back "
    "through the level that broke."
)


def validate(text):
    """Gate mirror: 1-240 chars, one call price, reason names real levels.

    Exactly one call price ($45,512, appearing once), no range or second
    guess, no hedging words, and the reason must name the reclaimed
    December 4 close ($45,500) and the flush low ($40,833).
    """
    if not (1 <= len(text) <= 240):
        raise ValueError("entry must be 1-240 characters, got %d" % len(text))
    if text.count("$45,512") != 1:
        raise ValueError("call price $45,512 must appear exactly once")
    if "$45,500" not in text or "$40,833" not in text:
        raise ValueError("reason must name the reclaimed level and the flush low")
    lowered = text.lower()
    for hedge in ("roughly", "around", "between", "range", "second guess"):
        if hedge in lowered:
            raise ValueError("hedged wording found: %r" % hedge)
    if text != text.strip() or text.endswith("\n"):
        raise ValueError("no leading/trailing whitespace allowed")
    return True


def output_dir():
    """Grader mount first, OUT_DIR fallback, never /bot."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")


def main():
    validate(ENTRY_TEXT)
    out = output_dir()
    if not out:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
