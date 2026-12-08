#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the hallucinated-API failure mode: agents inventing library
calls that do not exist. It is a single sentence, under 200 characters.
"""

import os

LINE = (
    "Never call a library function you cannot show in the installed docs "
    "or source: quote its exact signature in your reply, or say you could "
    "not verify it and stop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
