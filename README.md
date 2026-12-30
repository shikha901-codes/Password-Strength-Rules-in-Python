# PassGuard - Password Strength Analyzer

A Python-based cybersecurity project developed during
the SkillMe Cybersecurity Internship.

PassGuard evaluates password strength, identifies
predictable patterns, calculates estimated entropy,
and provides security improvement recommendations.

## Features

- Password length and complexity analysis
- Common password detection
- Password entropy estimation
- Dictionary word detection
- Keyboard pattern detection
- Numeric and alphabet sequence detection
- Repeated character detection
- Year pattern detection
- Intelligent penalty-based scoring
- Theoretical brute-force guessing time estimation
- Automated testing using Pytest
- Hidden password input
- Local password analysis without storing passwords

## Technologies Used

- Python 3
- Kali Linux
- Regular Expressions (Regex)
- Pytest
- Git and GitHub

## Week 1 - Password Strength Rules

- Implemented password complexity rules
- Developed password scoring system
- Added common password detection
- Added password improvement suggestions
- Implemented secure password input

## Week 2 - Advanced Password Analysis

| Day | Task |
|-----|------|
| Day 1 | Password entropy calculation |
| Day 2 | Dictionary word detection |
| Day 3 | Advanced pattern detection |
| Day 4 | Intelligent password scoring |
| Day 5 | Automated Pytest testing |
| Day 6 | Password guessing time estimation |
| Day 7 | Documentation and final verification |

## Installation

Clone this repository and open the project directory.

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Usage

```bash
python3 passguard.py
```

Select option 1 to analyze a password.

Select option 2 to exit.

## Automated Testing

The project includes 20 automated test cases covering:

- Entropy calculation
- Dictionary detection
- Pattern detection
- Intelligent scoring
- Guessing time estimation

Run tests using:

```bash
python3 -m pytest -v
```

## Privacy

Passwords are entered using hidden input and are
analyzed locally. The application does not intentionally
store or transmit entered passwords.

## Limitations

- Local dictionary and common password lists are limited.
- Pattern detection uses predefined rules.
- Scoring penalties are custom project heuristics.
- Entropy estimates assume random character selection.
- Guessing time estimates are theoretical and depend on
  assumed guessing speeds.
- This project does not check live data breach databases.

## Future Improvements

- Integration with a privacy-preserving breach checking API
- Larger password dictionaries
- Advanced password strength estimation
- Graphical user interface
- Additional automated test coverage

## Developer

Shikha

Cybersecurity Intern | SkillMe
Computer Science and Engineering Student
