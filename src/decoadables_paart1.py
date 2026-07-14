import re

print("=" * 55)
print("        PASSWORD STRENGTH CHECKER")
print("=" * 55)

password = input("Enter your password: ")

score = 0
feedback = []

# Check password length
if len(password) >= 8:
    score += 1
else:
    feedback.append("Password should contain at least 8 characters.")

# Check uppercase letter
if re.search(r"[A-Z]", password):
    score += 1
else:
    feedback.append("Add at least one uppercase letter.")

# Check lowercase letter
if re.search(r"[a-z]", password):
    score += 1
else:
    feedback.append("Add at least one lowercase letter.")

# Check digit
if re.search(r"\d", password):
    score += 1
else:
    feedback.append("Add at least one number.")

# Check special character
if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
    score += 1
else:
    feedback.append("Add at least one special character.")

# Display password strength
print("\n" + "=" * 55)

if score <= 2:
    print("Password Strength : WEAK")
elif score == 3:
    print("Password Strength : MEDIUM")
elif score == 4:
    print("Password Strength : STRONG")
else:
    print("Password Strength : VERY STRONG")

print("=" * 55)

# Suggestions
if feedback:
    print("\nSuggestions to improve your password:")
    for item in feedback:
        print(f"- {item}")
else:
    print("\nExcellent! Your password meets all recommended security requirements.")

print("\nThank you for using Password Strength Checker!")