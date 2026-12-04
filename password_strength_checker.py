import re

def evaluate_password(password):
    """Evaluates password strength based on length and character variety."""
    feedback = []
    score = 0

    # Check 1: Length
    length = len(password)
    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1
    else:
        feedback.append("Make the password at least 8 characters long (12+ recommended).")

    # Check 2: Uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # Check 3: Lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # Check 4: Digits
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    # Check 5: Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\\[\]~`';]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., !, @, #, $, %).")

    # Classify password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, score, feedback

def main():
    print("--- Password Strength Checker ---")
    password = input("Enter a password to evaluate: ")

    if not password:
        print("Password cannot be empty.")
        return

    strength, score, feedback = evaluate_password(password)

    print(f"\nPassword Strength: {strength} (Score: {score}/6)")
    if feedback:
        print("Suggestions to improve security:")
        for tip in feedback:
            print(f" - {tip}")
    else:
        print("Great job! Your password meets all recommended security criteria.")

if __name__ == "__main__":
    main()
