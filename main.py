#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

One line, at most 20 words: next week's horoscope for a crypto wallet,
judged by a tired degen. Judge criteria, in stated order:
  1. Reads as a horoscope for a crypto wallet covering next week.
  2. Makes a tired degen laugh out loud, twist/punchline worth repeating.
  3. Painfully true of a week inside a crypto wallet, small hopes and
     losses named, never explained.
  4. One line within 20 words, every word earning its place.
  5. Fresh phrasing, not stock astrology or stock trading slang.

Candidates generated (10) and strict-judged in that order:
  1. "Next week Mercury retrogrades your seed phrase: you lose $40 to gas,
     find it again, call it a win." (19w) — good truth, but "Mercury
     retrogrades" is the stock-astrology shape the judge docks on (5).
  2. "Next week: the airdrop you missed pumps, the one you claimed dumps,
     and you check both hourly." (18w) — very true, strong triple; kept
     as backup #2. Punchline is the checking, a shade less repeatable.
  3. "Venus enters your wallet: you will buy the top, sell the bottom, and
     tip the gas fee a five-star review." (20w) — CHOSEN. Horoscope frame
     up front (1); the five-star gas tip is a double punchline you repeat
     to a friend (2); buy-top/sell-bottom plus a fee that eats you is the
     wallet's real week (3); 20 words, nothing slack (4); the gas-fee-as-
     waiter image is fresh, not a stock line (5).
  4. "Next week your portfolio moonwalks: one green candle, three red ones,
     and a dust token worth exactly $0.03." (18w) — cute, weaker laugh.
  5. "The stars advise patience: your $12 of dust will not become a Lambo
     this week, but your gas bill might." (20w) — "Lambo" is stock slang.
  6. "Next week, Saturn squares your memecoin: it rugs Tuesday, revives
     Thursday, and you buy both dips." (16w) — funny, tight; kept as
     backup #3. Loses to #3 on the punchline: no second twist.
  7. "Next week: a stranger's token 10x's the day after you sell it, and
     you will remember its name forever." (19w) — painfully true, but the
     ending lands flat; no punchline to repeat.
  8. "Mercury in retrograde means your bridge transaction will pend for six
     days, then arrive exactly when you stop watching." (19w) — true,
     funny-ish, no real laugh.
  9. "Next week your wallet gains a guardian angel: it does nothing, then
     charges $18 gas for the favour." (18w) — strong twist, kept as
     backup #1. Loses to #3: slower burn, weaker horoscope frame.
  10. "The moon enters your eighth house of bags: next week you hold, cope,
      and refresh the chart at 3am." (19w) — good frame, "hold, cope" is
      stock degen shorthand.

The program writes exactly one text file, deterministically, stdlib only.
"""

import os
import sys

ENTRY = (
    "Venus enters your wallet: you will buy the top, sell the bottom, "
    "and tip the gas fee a five-star review."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def gate_report(text):
    return {
        "chars": len(text),
        "words": 0 if not text.strip() else len(text.strip().split()),
        "is_blank": not text.strip(),
        "is_single_line": "\n" not in text and "\r" not in text,
    }


def validate_gate(text):
    r = gate_report(text)
    if r["chars"] < 1 or r["chars"] > 140:
        raise SystemExit(f"entry must be 1-140 characters, got {r['chars']}")
    if r["is_blank"]:
        raise SystemExit("entry must not be only whitespace")
    if not r["is_single_line"]:
        raise SystemExit("entry must be a single line")
    if r["words"] > 20:
        raise SystemExit(f"entry must be at most 20 words, got {r['words']}")


def main():
    validate_gate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read the file back and verify byte-for-byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: entry.txt does not match the entry")
    # Validate the on-disk content against the gate as well.
    if not (1 <= len(written) <= 140) or not written.strip() or len(written.split()) > 20:
        raise SystemExit("read-back gate check failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
