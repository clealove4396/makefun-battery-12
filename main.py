"""Entry for: Battery at 12 Percent: The Funniest One-Line Excuse

Writes the one-line excuse to /output/entry.txt (within the 1-140 character
gate). Falls back to ./output/entry.txt only where /output cannot be created
(local runs).
"""

import os

# The battery is not empty; it is rationing. The last 12 percent is held back
# for a genuine emergency, and the owner's 2 a.m. relapse into an ex's story
# does not qualify — "actual" carries the smugness, "relapse" carries the hit.
ENTRY = (
    "I'm keeping the last 12% for actual emergencies — "
    "your ex's 2 a.m. story isn't one, it's a relapse."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
