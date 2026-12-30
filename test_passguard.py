"""Automated tests for PassGuard."""

from entropy_analyzer import calculate_entropy
from dictionary_detector import detect_dictionary_words
from pattern_detector import detect_patterns
from score_analyzer import calculate_adjusted_score


DICTIONARY = {"password", "admin", "qwerty", "welcome"}
COMMON = {"password", "123456"}


# Entropy tests

def test_empty_password_entropy():
    assert calculate_entropy("") == 0


def test_numeric_entropy():
    assert calculate_entropy("1234") == 13.29


def test_longer_password_entropy():
    assert calculate_entropy("abcdef") > calculate_entropy("abc")


# Dictionary tests

def test_dictionary_detection():
    assert "password" in detect_dictionary_words(
        "Password123!", DICTIONARY
    )


def test_multiple_dictionary_words():
    assert len(detect_dictionary_words(
        "AdminPassword123", DICTIONARY
    )) == 2


def test_no_dictionary_words():
    assert detect_dictionary_words(
        "X7@mK9#p", DICTIONARY
    ) == []


# Pattern detection tests

def test_keyboard_pattern():
    assert "Keyboard pattern" in detect_patterns("Qwerty@99")


def test_ascending_numbers():
    assert "Numeric sequence" in detect_patterns("Test1234")


def test_descending_numbers():
    assert "Numeric sequence" in detect_patterns("Test4321")


def test_alphabet_sequence():
    assert "Alphabet sequence" in detect_patterns("Abcd@99")


def test_repeated_characters():
    assert "Repeated characters" in detect_patterns("Testaaaa")


def test_year_pattern():
    assert "Year pattern" in detect_patterns("Test2026")


# Intelligent scoring tests

def test_common_password_score():
    score, reasons = calculate_adjusted_score(
        "password", 35, COMMON, DICTIONARY
    )
    assert score == 0


def test_multiple_penalties():
    score, reasons = calculate_adjusted_score(
        "Qwerty@2026", 80, COMMON, DICTIONARY
    )
    assert score == 35


def test_no_penalties():
    score, reasons = calculate_adjusted_score(
        "X7@mK9#p", 80, COMMON, DICTIONARY
    )
    assert score == 80
    assert reasons == []
