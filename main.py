#!/usr/bin/env python3
# One line promoting Indonesia to the world:
import os

SENTENCE = "Indonesia: where sunrise hikes end in volcano craters, lunch is rendang that ruins all other food forever, and strangers become family before the coffee cools — book the ticket, thank me later."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
