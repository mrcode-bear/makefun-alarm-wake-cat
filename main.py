"""World's Worst Alarm Clock: Wake the Cat.

One line, at most 200 characters, about the worst alarm clock ever,
written to /output/entry.txt for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = (
    "My alarm doesn't beep; it crinkles a treat bag at 5 AM, so the cat "
    "wakes me, the neighbors, and three ancestors, all demanding "
    "breakfast."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
