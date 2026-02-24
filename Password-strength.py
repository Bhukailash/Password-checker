import re
def password_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 2
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add at least one digit")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2
    else:
        suggestions.append("Add at least one special character (!@#$%^&* etc.)")

    if score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Moderate\n"
    else:
        strength = "Weak\n"

    return strength, suggestions

if __name__ == "__main__":
    pwd = input("Enter a password to check: ")
    strength, suggestions = password_strength(pwd)
    print(f"\nPassword Strength: {strength}")
    if suggestions:
        print("Suggestions to improve your password:")
        for s in suggestions:
            print(f"- {s}")