"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single entry line to /output/entry.txt.
"""

import os

LINE = (
    "You killed my idea Tuesday, presented it Thursday as your "
    "'new direction,' then asked why I wasn't more proactive "
    "— pick a villain arc."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
