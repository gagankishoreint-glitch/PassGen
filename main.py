"""Command-line interface for PassGen.

Mirrors the algorithms in :mod:`generators` but is driven from the terminal.
Intended as a lightweight alternative to the Tkinter GUI.
"""

from __future__ import annotations

import secrets
import time

from generators import generate_diceware, generate_random

SPECIAL_CHARACTERS = [
    "!",
    "@",
    "#",
    "$",
    "%",
    "^",
    "&",
    "*",
    "`",
    "~",
    "/",
    "?",
    "-",
]

GAGU_ALGORITHM = ("reverse", "skip", "change-to-special_characters")


def _prompt_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a whole number.")


def _diceware_cli() -> str:
    num_words = _prompt_int("\nHow many words do you want?: ")
    password, error = generate_diceware(num_words)
    if error:
        return error
    return password


def _gagu_cli() -> str:
    print("-----GAGU-ALGO-PROCESSING-----")
    word_count = _prompt_int("Enter word-count: ")
    password_divided = []
    for _ in range(word_count):
        while True:
            keyword = input(
                "Please enter keyword that is not your name, number, or address: "
            ).strip()

            time.sleep(0.5)
            if not keyword or len(keyword) <= 2:
                print("----Checking----")
                print("oops, enter valid keyword")
                continue
            break
        action = secrets.choice(GAGU_ALGORITHM)
        if action == "reverse":
            password_divided.append(keyword[::-1])
        elif action == "skip":
            continue
        elif action == "change-to-special_characters":
            password_divided.append(secrets.choice(SPECIAL_CHARACTERS))

    if not password_divided:
        password_divided.append(secrets.choice(SPECIAL_CHARACTERS))
    return "".join(password_divided)


def _random_cli() -> str:
    length = _prompt_int("Enter the length: ")
    spec = input(
        "Do you need special characters in this password? (yes/no): "
    ).lower().strip()
    include_spec = spec.startswith("y")
    custom_spec = ""
    if include_spec:
        custom_spec = input("Enter your special character(s) (or leave blank): ")
    password, _ = generate_random(length, include_spec, custom_spec)
    return password


def main() -> None:
    print(
        "Welcome. We will generate a password based on your choice:\n"
        "1) Strong and memorable (Diceware)\n"
        "2) GAGU algorithm (keywords)\n"
        "3) Random characters\n"
    )
    time.sleep(0.5)
    choice = input("Type 1, 2, or 3: ").strip()

    if choice == "1":
        print(_diceware_cli())
    elif choice == "2":
        print(_gagu_cli())
    elif choice == "3":
        sure = input("Are you sure? (yes/no): ").lower().strip()
        if sure == "yes":
            print(_random_cli())
        else:
            print("Returning to main menu.\n")
            main()
    else:
        print("Invalid choice. Please pick 1, 2, or 3.\n")
        main()


if __name__ == "__main__":
    main()
