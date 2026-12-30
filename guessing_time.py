"""Theoretical password guessing time estimator."""

from entropy_analyzer import calculate_entropy


ATTACK_SPEEDS = {
    "Slow guessing": 100,
    "Fast guessing": 1000000,
    "High-speed offline guessing": 1000000000,
    "Extreme offline guessing": 1000000000000
}


def estimate_guessing_time(pw, guesses_per_second):

    if guesses_per_second <= 0:
        raise ValueError("Guessing speed must be positive.")

    if not pw:
        return 0.0

    entropy = calculate_entropy(pw)
    combinations = 2 ** entropy

    return combinations / (2 * guesses_per_second)


def format_time(seconds):

    if seconds < 1:
        return f"{seconds:.3g} seconds"

    if seconds < 60:
        return f"{seconds:.2f} seconds"

    if seconds < 3600:
        return f"{seconds / 60:.2f} minutes"

    if seconds < 86400:
        return f"{seconds / 3600:.2f} hours"

    if seconds < 31536000:
        return f"{seconds / 86400:.2f} days"

    years = seconds / 31536000

    if years >= 1000000:
        return f"{years:.2e} years"

    return f"{years:,.2f} years"


def analyze_guessing_time(pw):

    results = {}

    for attack, speed in ATTACK_SPEEDS.items():
        seconds = estimate_guessing_time(pw, speed)
        results[attack] = format_time(seconds)

    return results
