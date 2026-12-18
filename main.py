#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Candidates considered:
1. "I opened the fridge at midnight and the leftover chicken looked at me
   like I'd been caught cheating on sleep." - cute, but the joke is vague
   and "cheating on sleep" needs unpacking.
2. "Opening the fridge at midnight is just texting your ex: you know
   nothing good is in there, but you check anyway." - ex-texting simile is
   well worn; freshness suffers.
3. "I stood in the fridge light at midnight, refreshing it like a webpage,
   in case the leftovers had updated." - close, but "refreshing" alone is
   a familiar internet joke.
4. Chosen: the video-game respawn version below. It is specific to that
   exact 12 a.m. behaviour (close door, reopen seconds later), the twist
   lands on the final word, and every word earns its place.
"""

import os

LINE = (
    "At midnight I closed the fridge and reopened it ten seconds later, "
    "hoping the leftovers had respawned as something better."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
