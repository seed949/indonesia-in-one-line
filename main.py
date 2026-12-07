#!/usr/bin/env python3
"""Write the entry: a single vivid line that makes someone who has never been to Indonesia want to book a flight."""
import os

SENTENCE = "Indonesia: where sunrise hikes end in volcano craters, lunch is rendang that ruins every other meal forever, and strangers feel like family before the coffee cools — book the ticket now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
