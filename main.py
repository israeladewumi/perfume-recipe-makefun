import os

ENTRY_TEXT = (
    "Madam Moiselle-inspired, 40 drops: "
    "orange3 mandarin3 FCF bergamot2 orange blossom2/"
    "Turkish rose6 jasmine4 ylang ylang2 mimosa2/"
    "patchouli5 white musk4 vanilla3 tonka2 vetiver1 opoponax1. "
    "Base>heart>top +8ml ethanol; macerate 3wk, shake. "
    "Patch-test 24h; flammable; avoid eyes/kids."
)

MAX_CHARS = 280

# Concentrate proportions in drops, by note family. The families sum to
# 10 + 14 + 16 = 40 drops (25% / 35% / 40%); 40 drops is about 2 ml, so
# 2 ml of oils in 8 ml of ethanol gives a 10 ml batch at 20% strength.
TOP_DROPS = (3, 3, 2, 2)
HEART_DROPS = (6, 4, 2, 2)
BASE_DROPS = (5, 4, 3, 2, 1, 1)


def check_proportions():
    total = sum(TOP_DROPS) + sum(HEART_DROPS) + sum(BASE_DROPS)
    if total != 40:
        raise ValueError(f"drops sum to {total}, not 40")
    return total


def validate(text):
    count = len(text)
    if count < 1:
        raise ValueError("entry is empty")
    if count > MAX_CHARS:
        raise ValueError(f"entry is {count} chars, over {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return count


def main():
    check_proportions()
    validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
