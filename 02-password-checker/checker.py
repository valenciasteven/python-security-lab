# Week 2: loops and conditionals
from getpass import getpass

COMMON_PASSWORDS = [
    "password", "password1", "password123", "123456", "123456789", "qwerty", "abc123", "welcome", "letmein", "admin", "iloveyou"
]
password = getpass("Password to check: ")

has_upper = False
has_lower = False
has_digit = False
has_symbol = False

length_ok = len(password) >= 12

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    else:
        has_symbol = True

checks = {
    "At least 12 characters": length_ok,
    "Uppercase letter": has_upper,
    "Lowercase letter": has_lower,
    "Digit": has_digit,
    "Symbol": has_symbol
}

score = 0
for check, passed in checks.items():
    if passed:
        score += 1
        print(f"[PASS] {check}")
    else:
        print(f"[FAIL] {check}")

print(f"Password score: {score}/{len(checks)}")

if score == 5:
    rating = "Strong"
elif score >= 3:
    rating = "Medium"
else:
    rating = "Weak"

if "password" in password.lower() or "123" in password.lower():
    print("[WARN] Contains a common pattern ('password' or '123').")
    rating = "Weak"

if password.lower() in COMMON_PASSWORDS:
    print("[WARN] This password is on the common passwords list.")
    rating = "Weak"

print(f"Rating: {rating}")