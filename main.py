"""Cold email formula any sales team can send: writes the entry text.

Four distinct subject variants, a two-sentence personalized opener with
obvious placeholders, one proof line, a single reply-yes CTA, and a
three-day follow-up with an easy opt-out. Copy, fill the brackets, send.
Works for any product: swap the bracketed facts, keep the structure.
"""

import os

ENTRY = """SUBJECT — pick one:
1. [Name], quick idea for [Company]
2. Saw [trigger] — worth 15 minutes?
3. Still wrestling with [pain] at [Company]?
4. [Result] in [timeframe], no [usual hassle]

Hi [Name] — saw [specific trigger: launch / hire / post] at [Company]. Teams like yours tell us [pain] quietly eats [hours or $] every [week], and nobody owns fixing it.

[Product] helps [role] [outcome] by [mechanism], without [usual hassle]. [Similar company] used it to [metric result] in [timeframe] — same team size, no new headcount.

Worth a 15-minute look on Thursday? Reply "yes" and I will send two times that fit your calendar. No deck, no pitch: just your numbers and whether we beat them.

— [Your name], [Title], [Product]

FOLLOW-UP (send 3 days later, same thread):
[Name], floating this up once. If [pain] is not a priority, reply "close" and I will stop. If it is, 15 minutes on Thursday shows exactly how [similar company] got [result]. Worth it?"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
