"""Write the group-chat-ender entry to /output/entry.txt.

Entry: 115 characters excluding the trailing newline, 19 words.
Within the 1-280 character gate and the 25-word limit.
"""

import os

ENTRY = "Official ruling: everyone's right, nobody's happy, and the next person to type owes the group snacks and a summary."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
