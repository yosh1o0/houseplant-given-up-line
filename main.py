"""One line from a houseplant that has given up.

Candidates considered:
- "I have seen the watering schedule. It is a rumor."
- "Tell the succulent I died doing what I loved: nothing, slowly."
- "You call it neglect; I call it the first honest thing between us."
- "Keep the pot. I was never really in it."
- "Water me or don't. I have made my peace with the windowsill."
The windowsill one lands best: resigned, dry, and visual. Sharpened
after a first run: adding the fake plastic replacement gives the
resignation a sting and a reason, and it still reads in one breath.
"""
import os

LINE = ("Water me or don't. I have made my peace with the windowsill, "
        "and the plastic one can have my spot.")


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
