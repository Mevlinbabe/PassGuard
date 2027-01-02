import getpass
import math
import re

KEYBOARD_SEQUENCES = [
    "qwerty",
    "asdf",
    "zxcv",
    "1234",
    "2345",
    "3456",
    "4567",
    "5678",
    "6789",
    "9876"
]
def calculate_entropy(pw):
    pool_size = 0

    if any(char.islower() for char in pw):
        pool_size += 26

    if any(char.isupper() for char in pw):
        pool_size += 26

    if any(char.isdigit() for char in pw):
        pool_size += 10

    if any(not char.isalnum() for char in pw):
        pool_size += 32

    if pool_size == 0:
        return 0

    return len(pw) * math.log2(pool_size)

def check_length(pw):
    if len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    else:
        return 0



def check_lowercase(pw):
    return 1 if any(char.islower() for char in pw) else 0



def check_uppercase(pw):
    return 1 if any(char.isupper() for char in pw) else 0



def check_digits(pw):
    return 1 if any(char.isdigit() for char in pw) else 0



def check_symbols(pw):
    return 1 if any(not char.isalnum() for char in pw) else 0



def calculate_score(pw):
    score = check_length(pw)
    score += check_lowercase(pw)
    score += check_uppercase(pw)
    score += check_digits(pw)
    score += check_symbols(pw)

    if is_common_password(pw):
        score -= 2

    if has_keyboard_sequence(pw):
        score -= 1

    if has_repeated_characters(pw):
        score -= 1

    if has_year_pattern(pw):
        score -= 1

    return max(0, score)



def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"



def get_tips(pw):
    tips = []

    if check_length(pw) == 0:
        tips.append("Use at least 8 characters.")

    if check_lowercase(pw) == 0:
        tips.append("Add at least one lowercase letter.")

    if check_uppercase(pw) == 0:
        tips.append("Add at least one uppercase letter.")

    if check_digits(pw) == 0:
        tips.append("Add at least one number.")

    if check_symbols(pw) == 0:
        tips.append("Add at least one special symbol.")

    return tips

def is_common_password(pw):
    with open("common.txt", "r") as file:
        common_passwords = file.read().splitlines()

    return any(password.lower() in pw.lower() for password in common_passwords)

def has_keyboard_sequence(pw):
    password = pw.lower()

    for sequence in KEYBOARD_SEQUENCES:
        if sequence in password:
            return True

    return False

def has_repeated_characters(pw):
    for i in range(len(pw) - 2):
        if pw[i] == pw[i + 1] == pw[i + 2]:
            return True

    return False

def has_year_pattern(pw):
    years = re.findall(r'(?:19|20)\d{2}', pw)
    return len(years) > 0


def main():
    password = getpass.getpass("Enter your password: ")

    score = calculate_score(password)
    strength = get_strength(score)
    entropy = calculate_entropy(password)

    print("Password strength:", strength)
    print("Estimated entropy:", round(entropy, 2), "bits")

    if is_common_password(password):
        print("Warning: Password contains a common word or password.")

    if has_keyboard_sequence(password):
        print("Warning: Password contains a predictable keyboard or number sequence.")

    if has_repeated_characters(password):
        print("Warning: Password contains repeated characters.")

    if has_year_pattern(password):
        print("Warning: Password contains a year pattern.")

    tips = get_tips(password)

    if tips:
        print("Suggestions:")
        for tip in tips:
            print("-", tip)
    else:
        print("No basic character improvements needed.")

if __name__ == "__main__":
    main()