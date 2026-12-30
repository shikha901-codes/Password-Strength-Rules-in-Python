"""Automated tests for password guessing time."""

import pytest

from guessing_time import (
    estimate_guessing_time,
    format_time,
    analyze_guessing_time
)


def test_empty_password():
    assert estimate_guessing_time("", 100) == 0


def test_numeric_password():
    result = estimate_guessing_time("1234", 1000)
    assert result == pytest.approx(5, rel=0.01)


def test_faster_guessing():
    slow = estimate_guessing_time("Abc@1234", 100)
    fast = estimate_guessing_time("Abc@1234", 1000000)

    assert fast < slow


def test_time_formatting():
    assert format_time(120) == "2.00 minutes"


def test_all_attack_speeds():
    results = analyze_guessing_time("X7@mK9#p")
    assert len(results) == 4
