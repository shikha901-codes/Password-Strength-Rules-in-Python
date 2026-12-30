
"""Common dictionary word detection module."""

from pathlib import Path


def load_dictionary():
    path = Path(__file__).with_name("dictionary.txt")

    return {
        line.strip().casefold()
        for line in path.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    }


def detect_dictionary_words(pw, dictionary):
    password = pw.casefold()
    detected_words = []

    for word in sorted(dictionary):
        if len(word) >= 4 and word in password:
            detected_words.append(word)

    return detected_words
