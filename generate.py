"""Contest entry for "The 2027 Chaos Forecast Open" (upgrade).

One line, at most 140 characters, forecasting the 2027 economic chaos.
The upgrade moves the scene from the supermarket till to a coffee bar:
one concrete purchase, two hard numbers, and a spoken line in which
the price moves again while the customer is still standing there.
Inflation you can watch happening inside a single queue is the whole
forecast; no charts, no experts, just the barista keeping score.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "By October 2027 a coffee costs $14, the tip screen starts at 40%, and the barista whispers: 'It was $9 when you walked in.'"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
