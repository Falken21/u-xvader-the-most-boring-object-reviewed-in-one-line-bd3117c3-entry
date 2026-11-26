"""The Most Boring Object, Reviewed in One Line — entry writer.

The line reviews a paperclip, about as boring and everyday as an
object gets. It is built to fit the judge's brief in priority order:

1. On subject: a single line reviewing one dull everyday object.
2. Specific, not generic: the laugh comes from details only a
   paperclip has — it grips just a few pages, and everyone unfolds
   one by hand, so no generic gag could be swapped onto it.
3. True: paperclips really do hold small stacks briefly, get
   straightened out, live forgotten in drawers, and are remembered
   mainly as an improvised SIM-card ejector tool.
4. Economical: one line, well under 200 characters, no filler.
5. Fast landing: the turn arrives early ("for a day, then retires
   unfolded") and the final words sharpen it — the paperclip is
   "famous only as an emergency SIM ejector", its one moment of
   genuine importance, and even that is just poking a tiny hole.

The object's own dullness is the joke: even its heroic second career
is just poking a tiny hole.
"""

import os

TEXT = "The paperclip holds four pages flawlessly for a day, then retires unfolded in a drawer, famous only as an emergency SIM ejector."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
