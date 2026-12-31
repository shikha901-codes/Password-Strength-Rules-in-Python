from guessing_time import analyze_guessing_time
"""Local password strength education tool."""
import getpass
import warnings
from pathlib import Path
import sys
from pattern_detector import detect_patterns
from score_analyzer import calculate_adjusted_score
from entropy_analyzer import calculate_entropy, calculate_pool_size
from dictionary_detector import load_dictionary, detect_dictionary_words

def check_length(pw):
    return 40 if len(pw) >= 15 else 20 if len(pw) >= 8 else 0


def check_lowercase(pw):
    return 15 if any(c.islower() for c in pw) else 0


def check_uppercase(pw):
    return 15 if any(c.isupper() for c in pw) else 0


def check_digit(pw):
    return 15 if any(c.isdigit() for c in pw) else 0


def check_symbol(pw):
    return 15 if any(not c.isalnum() and not c.isspace() for c in pw) else 0


def load_common():
    path = Path(__file__).with_name('common.txt')
    return {line.strip().casefold() for line in path.read_text(encoding='utf-8').splitlines() if line.strip()}


def calculate_score(pw, common):
    if pw.casefold() in common:
        return 0
    return sum(check(pw) for check in (check_length, check_lowercase, check_uppercase, check_digit, check_symbol))


def classify_strength(pw, common, score=None):
    if score is None:
        score = calculate_score(pw, common)
    if len(pw) < 8 or score < 50:
        return 'Weak'
    if len(pw) < 15 or score < 80:
        return 'Medium'
    return 'Strong'


def get_suggestions(pw, common):
    tips = []
    if pw.casefold() in common:
        tips.append('Avoid common passwords; choose a unique replacement.')
    for passed, tip in [(len(pw) >= 15, 'Use at least 15 characters.'), (check_lowercase(pw), 'Add lowercase letters.'), (check_uppercase(pw), 'Add uppercase letters.'), (check_digit(pw), 'Add numbers.'), (check_symbol(pw), 'Add special characters.')]:
        if not passed:
            tips.append(tip)
    return tips


def color(text, code):
    return f'\033[{code}m{text}\033[0m' if sys.stdout.isatty() else text


def display_report(pw, common, dictionary):
    base_score = calculate_score(pw, common)
    score, reasons = calculate_adjusted_score(pw, base_score, common, dictionary)
    strength = classify_strength(pw, common, score)
    print('\nSECURITY RULE ANALYSIS\n' + '-' * 48)
    for label, passed in [('Minimum length (15 characters)', len(pw) >= 15), ('Lowercase letters', check_lowercase(pw)), ('Uppercase letters', check_uppercase(pw)), ('Numeric characters', check_digit(pw)), ('Special characters', check_symbol(pw))]:
        print(f'{label:34} {color("PASS", "32") if passed else color("FAIL", "31")}')
    print('\nINTELLIGENT PASSWORD SCORING')
    print('-' * 48)
    print(f'Base Score: {base_score}/100')
    for reason in reasons:
        print('-', reason)
    if not reasons:
        print('No score penalties applied.')
    print(f'Adjusted Security Score: {score}/100')
    shade = {'Weak': '31', 'Medium': '33', 'Strong': '32'}[strength]
    print(color('█' * (score // 5) + '░' * (20 - score // 5), shade))
    print('Password Strength:', color(strength.upper(), shade))
    print('Common Password:', 'MATCH — avoid this password' if pw.casefold() in common else 'No match in local list')
    print('\nPASSWORD ENTROPY ANALYSIS')
    print('-' * 48)
    print(f'Password Length: {len(pw)} characters')
    print(f'Character Pool Size: {calculate_pool_size(pw)}')
    print(f'Estimated Entropy: {calculate_entropy(pw)} bits')
    print('Note: Predictable patterns may reduce actual strength.')
    print('\nDICTIONARY WORD ANALYSIS')
    print('-' * 48)
 
    detected_words = detect_dictionary_words(pw, dictionary)

    if detected_words:
        print(color('WARNING: Common dictionary words detected!', '31'))
        print(f'Number of matches: {len(detected_words)}')
        print('Suggestion: Avoid predictable words in passwords.')
    else:
        print(color('No common dictionary words detected.', '32'))



    print('\nPASSWORD GUESSING TIME ESTIMATION')
    print('-' * 48)

    guessing_results = analyze_guessing_time(pw)

    for attack, estimated_time in guessing_results.items():
        print(f'{attack}: {estimated_time}')

    print('Note: These are theoretical brute-force estimates.')
    print('Predictable passwords may be guessed much faster.')

    print('\nPASSWORD PATTERN ANALYSIS')
    print('-' * 48)

    patterns = detect_patterns(pw)

    if patterns:
        print(color('WARNING: Predictable patterns detected!', '31'))
        for pattern in patterns:
            print('-', pattern)
        print(f'Total pattern types: {len(patterns)}')
    else:
        print(color('No predictable patterns detected.', '32'))

    print('\nIMPROVEMENT SUGGESTIONS')
    for tip in get_suggestions(pw, common) or ['All scoring rules satisfied.']:
        print('-', tip)
    print('- Use unique passwords; consider a password manager.')
    print('\nPrivacy: Password is not printed or saved.')
    print('Note: Rule-based score is an estimate, not a security guarantee.')


def main():
    try:
        common = load_common()
        dictionary = load_dictionary()
    except OSError:
        print('Cannot load common.txt or dictionary.txt.')
        return

    print(color('PASSGUARD | Password Strength Rules in Python', '36'))
    print('Developed by Shikha | Cybersecurity Internship')

    try:
        while True:
            choice = input('\n[1] Analyze Password\n[2] Exit\nSelect an option: ').strip()

            if choice == '2':
                break

            if choice != '1':
                print('Please select 1 or 2.')
                continue

            with warnings.catch_warnings():
                warnings.simplefilter('error', getpass.GetPassWarning)
                pw = getpass.getpass('Enter your password: ')

            display_report(pw, common, dictionary)
            del pw

    except (EOFError, KeyboardInterrupt, getpass.GetPassWarning):
        print('\nSession ended. Use an interactive terminal for hidden input.')


if __name__ == '__main__':
    main()
