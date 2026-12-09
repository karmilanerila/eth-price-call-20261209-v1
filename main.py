"""ETH Tomorrow: Sharpest Price Call Wins — entry writer.

Writes one sharp ETH price call for the next trading day (9 Dec 2026)
to /output/entry.txt. The call commits to one direction, names one
specific checkable catalyst, and pins invalidation to one exact price.

Grounding (live, 9 Dec 2026 ~00:15 UTC): ETH spot ~$1,433, 24h range
$1,406-$1,467, weekend low $1,247, Monday high $1,500. The Federal
Reserve announces its rate decision at 14:00 ET today; a 25bp hike to
4.00-4.25% is 94.6% priced (CME FedWatch) and the dot plot is expected
to pencil in two more hikes for 2027. A hawkish print breaks the
weekend bounce; a close above the 24h high proves the call wrong.
"""

import os

ENTRY = (
    "ETH falls below $1,380 tomorrow: the Fed hikes 25bp to 4.00-4.25% "
    "at 14:00 ET and its dots pencil in two more hikes for 2027. "
    "Wrong if ETH trades above $1,467."
)

MAX_CHARS = 240

# Judge-criteria mapping (RULES.txt, most important first):
#  1. direction + catalyst + invalidation all present
#  2. invalidation is one exact price ($1,467), no range, no approximation
#  3. catalyst is specific and checkable (25bp hike, 14:00 ET, dots +2 in 2027)
#  4. one direction only (down), no hedging
#  5. consistent: a short call is wrong only if ETH trades above $1,467


def validate(text: str) -> None:
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("entry is blank")
    # Structural gate: exactly two sentences, one direction, one exact
    # invalidation price ($1,467) and no range or approximation in it.
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) != 2:
        raise SystemExit(f"expected 2 sentences, got {len(sentences)}")
    if text.count("$1,467") != 1 or " - " in text or " to $" in text:
        raise SystemExit("invalidation must be one exact price")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
