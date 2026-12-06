"""
Number Guessing Game & Word Counter (CLI)
Features: randomized number guessing game, file-based word counter.
"""

import random
import re
from collections import Counter


# ---------- Input helpers ----------

def get_int(prompt, low=None, high=None):
    """Keep asking until the user enters a valid whole number (optionally within a range)."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if low is not None and value < low:
            print(f"  Number must be at least {low}.")
            continue
        if high is not None and value > high:
            print(f"  Number must be at most {high}.")
            continue
        return value


def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please type y or n.")


# ---------- Feature 1: Number guessing game ----------

DIFFICULTIES = {
    "1": ("Easy", 1, 10, 5),       # name, min, max, max attempts
    "2": ("Medium", 1, 50, 7),
    "3": ("Hard", 1, 100, 7),
}


def play_round():
    print("\nChoose difficulty:")
    for key, (name, low, high, tries) in DIFFICULTIES.items():
        print(f"  {key}. {name} (number between {low} and {high}, {tries} attempts)")

    choice = ""
    while choice not in DIFFICULTIES:
        choice = input("Difficulty: ").strip()
        if choice not in DIFFICULTIES:
            print("  Please choose 1, 2 or 3.")

    name, low, high, max_attempts = DIFFICULTIES[choice]
    secret = random.randint(low, high)
    attempts = 0

    print(f"\nI'm thinking of a number between {low} and {high}. You have {max_attempts} attempts.")

    while attempts < max_attempts:
        guess = get_int(f"Attempt {attempts + 1}/{max_attempts} - your guess: ", low, high)
        attempts += 1

        if guess == secret:
            print(f"  Correct! You got it in {attempts} attempt(s).")
            return True, attempts
        elif guess < secret:
            print("  Too low!")
        else:
            print("  Too high!")

    print(f"  Out of attempts! The number was {secret}.")
    return False, attempts


def guessing_game():
    print("\n--- Number Guessing Game ---")
    played = 0
    won = 0
    best = None

    while True:
        success, attempts = play_round()
        played += 1
        if success:
            won += 1
            if best is None or attempts < best:
                best = attempts

        if not ask_yes_no("\nPlay again? (y/n): "):
            break

    print(f"\nSession summary: played {played}, won {won}, lost {played - won}.")
    if best is not None:
        print(f"Best score: {best} attempt(s).")


# ---------- Feature 2: Word counter ----------

def analyze_text(text):
    """Return statistics about a block of text."""
    lines = text.splitlines()
    words = re.findall(r"[A-Za-z0-9']+", text.lower())
    return {
        "lines": len(lines),
        "words": len(words),
        "characters": len(text),
        "unique": len(set(words)),
        "frequency": Counter(words),
    }


def word_counter():
    print("\n--- Word Counter ---")
    path = input("Enter file path (e.g. sample.txt), or 'back': ").strip().strip('"')
    if path.lower() == "back" or not path:
        return

    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print("  Error: file not found. Check the name/path and try again.")
        return
    except PermissionError:
        print("  Error: no permission to read that file.")
        return
    except UnicodeDecodeError:
        print("  Error: this doesn't look like a plain text file.")
        return
    except OSError as e:
        print(f"  Error reading file: {e}")
        return

    stats = analyze_text(text)

    print(f"\nResults for '{path}':")
    print(f"  Lines           : {stats['lines']}")
    print(f"  Words           : {stats['words']}")
    print(f"  Characters      : {stats['characters']}")
    print(f"  Unique words    : {stats['unique']}")

    if stats["words"] > 0:
        print("\n  Top 5 most common words:")
        for word, count in stats["frequency"].most_common(5):
            print(f"    {word:<15} {count}")

    # Optional: search for one word
    target = input("\nSearch for a word (press Enter to skip): ").strip().lower()
    if target:
        print(f"  '{target}' appears {stats['frequency'].get(target, 0)} time(s).")


def create_sample_file():
    """Helper so the user can test the word counter quickly."""
    sample = (
        "Python is fun. Python is powerful.\n"
        "Learning Python step by step makes programming easy.\n"
        "Practice every day and the code will feel natural.\n"
    )
    with open("sample.txt", "w", encoding="utf-8") as f:
        f.write(sample)
    print("  Created 'sample.txt' in the current folder. Use it in the Word Counter.")


# ---------- Main menu ----------

def main():
    print("=== Number Guessing Game & Word Counter ===")
    while True:
        print("\nMain Menu")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Create sample.txt (for testing)")
        print("4. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            guessing_game()
        elif choice == "2":
            word_counter()
        elif choice == "3":
            create_sample_file()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter 1-4.")


if __name__ == "__main__":
    main()
