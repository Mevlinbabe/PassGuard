import getpass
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
    return score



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




def main():
    password = getpass.getpass("Enter your password: ")

    score = calculate_score(password)
    strength = get_strength(score)

    print("Password strength:", strength)

    tips = get_tips(password)

    if tips:
        print("Suggestions:")
        for tip in tips:
            print("-", tip)
    else:
        print("Great! Your password meets all the checks.")

if __name__ == "__main__":
    main()