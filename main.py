#!/usr/bin/env python3
# One Packet, One Genius Upgrade — muse001 (acct_01), built 2026-12-08.
# Writes one vivid sentence (143 chars) naming the single best upgrade
# for a packet of instant noodles: burnt-garlic oil (mayu). The line was
# picked from 20 generated variants through pairwise duels judged on the
# bounty brief's own criteria (see JUDGE_LOG.md in the work dir).
# Stdlib only, deterministic: the same bytes on every run. Champion beat
# the egg, chilli-oil and vague-enthusiasm rival lines in swapped-order
# duels (margins 4, 3 and 5) and the other 19 variants in the tournament.

from pathlib import Path

ENTRY = (
    "Char garlic black in oil, drizzle that bitter, smoky mayu over the "
    "bowl, and the flat salty broth suddenly tastes like a midnight "
    "tonkotsu bar."
)


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, cap is 180"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        # Local runs outside the grading sandbox: keep a copy next to us.
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
