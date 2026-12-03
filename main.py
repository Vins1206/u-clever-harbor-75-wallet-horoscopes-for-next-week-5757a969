#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line, at most 20 words, forecasting next week for a
crypto wallet in horoscope form. Pure stdlib.

The line was picked from six candidates against the judge's brief:
laugh first, then painfully true of a real wallet's week, then
compression and fresh phrasing. The winner's twist is the wallet
itself treating Etherscan like a horoscope — signing a contract
unread, then refreshing the explorer for reassurance.
"""

import os

HOROSCOPE = (
    "Saturn squares your approve button: next week you'll sign a "
    "contract you didn't read, then refresh Etherscan like a horoscope."
)


def main() -> None:
    words = HOROSCOPE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(HOROSCOPE) <= 140, f"char count {len(HOROSCOPE)} out of range"
    assert "\n" not in HOROSCOPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
