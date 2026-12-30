"""Intelligent password scoring module."""

from dictionary_detector import detect_dictionary_words
from pattern_detector import detect_patterns


PATTERN_PENALTIES = {
    "Keyboard pattern": 15,
    "Numeric sequence": 10,
    "Alphabet sequence": 10,
    "Repeated characters": 10,
    "Year pattern": 10
}


def calculate_adjusted_score(pw, base_score, common, dictionary):

    if pw.casefold() in common:
        return 0, ["Common password: automatic score of 0"]

    penalty = 0
    reasons = []

    words = detect_dictionary_words(pw, dictionary)

    if words:
        penalty += 20
        reasons.append("Dictionary word detected: -20")

    patterns = detect_patterns(pw)

    for pattern in patterns:
        points = PATTERN_PENALTIES.get(pattern, 0)
        penalty += points
        reasons.append(f"{pattern}: -{points}")

    final_score = max(0, min(100, base_score - penalty))

    return final_score, reasons
