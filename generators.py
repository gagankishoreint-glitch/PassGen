"""Core password-generation algorithms for PassGen.

Pure, importable logic with no GUI dependency. All randomness is drawn from
Python's :mod:`secrets` module so output is suitable for credentials.
"""

from __future__ import annotations

import secrets
import string
from pathlib import Path

# The dictionary lives next to this module so the app works regardless of the
# current working directory it is launched from.
DICE_FILE = Path(__file__).resolve().parent / "dice.txt"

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

# Operations the GAGU algorithm can apply to each keyword.
GAGU_ALGORITHM = (
    "reverse",
    "skip",
    "change-to-special_characters",
)


def generate_diceware(num_words):
    """Algorithm 1: Diceware generator loading from dice.txt."""
    dice_map = {}
    try:
        with open(DICE_FILE, "r") as file:
            for line in file:
                parts = line.split()
                if len(parts) == 2:
                    dice_map[parts[0]] = parts[1]
    except FileNotFoundError:
        return None, f"Error: '{DICE_FILE}' file was not found!"

    if not dice_map:
        return None, f"Error: '{DICE_FILE}' is empty or invalid."

    password_pieces = []
    for _ in range(num_words):
        five_digit_roll = "".join(secrets.choice("123456") for _ in range(5))
        matched_word = dice_map.get(five_digit_roll, "word")
        password_pieces.append(matched_word)

    return "-".join(password_pieces), None


def generate_gagu(keywords):
    """Algorithm 2: GAGU generator using user-provided keywords."""
    password_divided = []
    valid_keywords = 0

    for keyword in keywords:
        keyword = keyword.strip()
        if not keyword or len(keyword) <= 2:
            continue

        valid_keywords += 1
        action = secrets.choice(GAGU_ALGORITHM)

        if action == "reverse":
            password_divided.append(keyword[::-1])
        elif action == "skip":
            continue
        elif action == "change-to-special_characters":
            password_divided.append(secrets.choice(SPECIAL_CHARACTERS))

    if valid_keywords == 0:
        return None, "Please enter keywords longer than 2 characters!"

    # Never return an empty credential: if every keyword was skipped, fall back
    # to a single special character so the output always has some entropy.
    if not password_divided:
        password_divided.append(secrets.choice(SPECIAL_CHARACTERS))

    return "".join(password_divided), None


def generate_random(length, include_spec, custom_spec):
    """Algorithm 3: Standard random generator with custom specials."""
    string_set = string.ascii_letters + string.digits

    if include_spec:
        if custom_spec.strip():
            string_set += custom_spec.strip()
        else:
            string_set += "".join(SPECIAL_CHARACTERS)

    password_pieces = [secrets.choice(string_set) for _ in range(length)]
    return "".join(password_pieces), None
