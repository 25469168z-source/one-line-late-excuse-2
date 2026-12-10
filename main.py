# The Funniest One-Line Excuse for Being Late - original excuse for being late
# Short, unexpected and worth repeating: the cat quits your job before you arrive.
import os

EXCUSE = "My cat sat on my laptop and sent my boss an email saying I quit, so I spent the morning un-quitting."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
