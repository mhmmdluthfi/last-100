import os

LINE = "$38 for tomorrow's bus to my dad's town, $44 for shingles and nails to fix his leaking roof myself, $18 for coffee to share on his porch after \u2014 I never learned to say sorry out loud, but I can still show up with my hands."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
