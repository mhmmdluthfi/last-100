import os

LINE = "$38 for tomorrow's bus to my dad's town, $44 for shingles and nails to patch his leaking roof myself, $18 for coffee on his porch after \u2014 I never said sorry for leaving, but I can climb up and fix the hole I left behind."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
