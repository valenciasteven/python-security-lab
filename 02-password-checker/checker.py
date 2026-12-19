# Week 2: loops and conditionals

password = input("Password to check: ")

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

if not length_ok:
    print("Password must be at least 12 characters long.")

print(f"length: {len(password)}")
print(f"has_upper: {has_upper}")
print(f"has_lower: {has_lower}")
print(f"has_digit: {has_digit}")
print(f"has_symbol: {has_symbol}")

