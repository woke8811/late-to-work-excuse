#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse (at most 160 characters) to /output/entry.txt.
The joke: the alarm clock has unionized, and management (the snooze
button) has already signed the new contract.
"""
import os

TEXT = (
    "Sorry I'm late: my alarm clock unionized, demanded weekends off, "
    "and my snooze button already signed the new contract."
)
CAP = 160

# Keep the entry to exactly one unpadded line so the judge reads the
# excuse and nothing around it.
assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: also guard the word count so the line stays punchy,
    # and report the length when run by hand.
    assert len(TEXT.split()) <= 24, "excuse rambles; trim it"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"late-to-work-excuse: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
