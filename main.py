"""Contest entry for "The 2027 Chaos Forecast Open".

One line, at most 140 characters, forecasting the 2027 economic chaos:
a concrete scene, a number, and something a person would say out loud.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "By March 2027 eggs are $19 a dozen, the checkout queue is doing maths out loud, and the cashier just says: 'Blame the spreadsheet.'"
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
