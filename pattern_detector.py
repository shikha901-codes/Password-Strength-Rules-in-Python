"""Advanced password pattern detection module."""

import re


def detect_keyboard_pattern(pw):
    password = pw.casefold()

    patterns = [
        "qwerty", "qwer", "asdf",
        "zxcv", "qaz", "wsx",
        "1qaz", "2wsx"
    ]

    return any(pattern in password for pattern in patterns)


def detect_numeric_sequence(pw):
    digits = "0123456789"

    for i in range(len(digits) - 3):
        sequence = digits[i:i + 4]

        if sequence in pw or sequence[::-1] in pw:
            return True

    return False


def detect_alphabet_sequence(pw):
    password = pw.casefold()
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    for i in range(len(alphabet) - 3):
        sequence = alphabet[i:i + 4]

        if sequence in password or sequence[::-1] in password:
            return True

    return False


def detect_repeated_characters(pw):
    return bool(re.search(r"(.)\1{2,}", pw))


def detect_year(pw):
    return bool(re.search(r"(?:19|20)[0-9]{2}", pw))


def detect_patterns(pw):
    detected = []

    if detect_keyboard_pattern(pw):
        detected.append("Keyboard pattern")

    if detect_numeric_sequence(pw):
        detected.append("Numeric sequence")

    if detect_alphabet_sequence(pw):
        detected.append("Alphabet sequence")

    if detect_repeated_characters(pw):
        detected.append("Repeated characters")

    if detect_year(pw):
        detected.append("Year pattern")

    return detected
