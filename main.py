"""Charcoal Complaint: the toaster explains the burnt breakfast.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one English
line, no title or surrounding quotes.
Judge order: first-person toaster excuse for toast burnt black,
concrete specific detail, petty put-upon voice, punchline in
the back half, no generic filler. Drafts are scored in that
order; crowded angles (plain crumb-tray resentment, 'you never
clean me', setting blame alone) are combined into one specific
grudge with a workplace-complaint turn instead.
"""

import os

# (line, on_subject, concrete, voice, punchline, no_filler)
DRAFTS = [
    (
        "You set me to 6, shoved in a frozen bagel, then fished "
        "it out with a fork: I did not burn your breakfast, I "
        "filed a workplace complaint in charcoal.",
        5, 5, 5, 5, 5,
    ),
    (
        "Three years of raisin bread and you still have not "
        "emptied my crumb tray, so yes, this morning I kept "
        "the toast as evidence.",
        5, 5, 5, 4, 5,
    ),
    (
        "You press my lever twice every morning like I am "
        "lying about being done, so today I gave you the "
        "darkness you kept asking for.",
        5, 4, 5, 5, 4,
    ),
    (
        "I warned you with the first slice; the second one "
        "was me repeating myself in a louder colour.",
        5, 3, 4, 5, 4,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert not line.startswith('"')
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
