# PassGuard — Password Strength Rules in Python

A local command-line password strength checker developed by Shikha for the SkillMe cybersecurity internship.

## Features
- Separate functions for length, lowercase, uppercase, numbers and symbols.
- Score out of 100, Weak/Medium/Strong rating and improvement suggestions.
- Hidden input using getpass, coloured strength meter and rule-by-rule report.
- Case-insensitive common-password detection using common.txt.

## Setup and usage
Requires Python 3; no third-party packages are needed.

```bash
python3 -m venv venv
source venv/bin/activate
python3 passguard.py
```
Select 1 to analyze a sample password or 2 to exit.

## Scoring
Length earns 0, 20 or 40 points (under 8, 8–14, or 15+ characters). Each of four character categories earns 15 points. Common-password matches score zero. Weak: under 8 characters or score below 50. Medium: otherwise under 15 characters or score below 80. Strong: all other cases.

## Privacy and limitations
Passwords are not printed, logged, saved or transmitted by this tool. The common-password list is small and a non-match does not establish safety. The score is an educational heuristic, not a measure of actual guessing resistance. Character variety alone does not guarantee security.

## Legal and ethical note
Use this tool locally on your own machine. Scanning or attacking systems without ownership or written authorization may be illegal. Only test systems you own or have explicit written permission to test. Use dummy passwords for demonstrations.

## Demo samples
- abc123: Weak
- River2026!: Medium
- R8!vK2#pL9@mT4x: Strong

These are public demonstration values, not passwords to use for accounts.
