import re

# A small dictionary word list (you can expand this list)
dictionary_words = ["password", "admin", "user", "login", "welcome", "swing", "dibya"]

def check_password_strength(password):
    score = 0
    
    # 1. Length checks
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    # 2. Uppercase
    if re.search(r"[A-Z]", password):
        score += 1

    # 3. Lowercase
    if re.search(r"[a-z]", password):
        score += 1

    # 4. Numbers
    if re.search(r"[0-9]", password):
        score += 1

    # 5. Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # 6. Dictionary words
    lower_pass = password.lower()
    if not any(word in lower_pass for word in dictionary_words):
        score += 1

    # 7. Not reused or guessable (simple check for repeated patterns or sequences)
    if not (lower_pass in ["123456", "abcdef", "qwerty", "111111", "password"]):
        score += 1

    return score


def strength_label(score):
    if score <= 3:
        return "Weak"
    elif 4 <= score <= 6:
        return "Moderate"
    else:
        return "Strong"


if __name__ == "__main__":
    password = input("Enter your password: ")
    score = check_password_strength(password)
    print(f"\nTotal Score: {score}/8")
    print(f"Password Strength: {strength_label(score)}")
