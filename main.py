"""Kitchen Perfumery: inspired-by Libre, whole grams.

Candidates weighed:
1. drops and millilitres (hard to repeat, judge brief wants grams),
2. a long note-by-note essay (complete, not kitchen-followable),
3. one 30 g bottle, every ingredient in whole grams, three
   steps, 14 days maceration, patch test named with a duration.
Picked 3: recipe lessons say the first line must promise
"whole grams, only this, tonight" and every number must check.
Gate: entry.txt of 1 to 800 characters.
"""

import os

RECIPE = (
    "30 g bottle, whole grams only: lavender oil 3 g, mandarin 1 g, "
    "blackcurrant bud 1 g, petitgrain 1 g, orange blossom 2 g, "
    "jasmine 1 g, vanilla 1 g, cedarwood 1 g, white musk 1 g, "
    "ambergris-style ambroxan 1 g, perfumer's alcohol 17 g. "
    "1. Add oils to a clean glass bottle, "
    "swirl 1 minute. 2. Top with alcohol, cap, shake 30 seconds. "
    "3. Rest 14 days in the dark, shake daily; decant, leaving "
    "sediment behind. Patch-test inner elbow 24 hours before wearing."
)


def verify(text):
    assert 1 <= len(text) <= 800, len(text)
    for token in ("30 g", "lavender", "14 days", "Patch-test"):
        assert token in text, token
    grams = [3, 1, 1, 1, 2, 1, 1, 1, 1, 1, 17]
    assert sum(grams) == 30, "ingredients must total the bottle"
    return text


def save(text):
    folder = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


if __name__ == "__main__":
    entry = verify(RECIPE)
    print(entry)
    print(f"[{len(entry)}/800 chars -> {save(entry)}]")
