# PassGuard: Password Strength Checker

PassGuard is a Python-based command-line application that checks password strength and provides suggestions to help users create stronger passwords.

## Features

- Checks password length.
- Detects lowercase and uppercase letters.
- Checks for numbers and special characters.
- Calculates a password strength score.
- Classifies passwords as Weak, Medium, or Strong.
- Provides suggestions for improving weak passwords.
- Hides password input using Python's getpass module.
- Does not display or store the password entered by the user.

## Technologies Used

- Python 3.13
- Visual Studio Code
- Python Virtual Environment

## How to Run PassGuard

1. Install Python 3.13 or later.
2. Open the PassGuard project folder in your terminal.
3. Activate the virtual environment.
4. Run the application using:

   python passguard.py

5. Enter a sample password when prompted.
6. Review the password strength and improvement suggestions.

## Example Results

Weak password:
- Input: abc123
- Result: Weak

Strong password:
- Input: RiverStone2027@Secure
- Result: Strong

## Privacy and Security

PassGuard uses Python's getpass module to hide passwords during input. It does not print or intentionally save the password entered by the user.

## Ethical Disclaimer

This project is designed for local password-strength checking and educational purposes only. Attempting to scan, access, or attack systems that you do not own or do not have explicit permission to test is illegal and unethical.

## Author

Developed as part of the SkillMe Cybersecurity Internship Week 1 assignment.