# Password Strength Checker

Checks password for length, character types and common weak patterns, then gives it a score and a rating.

## Run it
python3 checker.py

## What it Checks
- At least 12 characters, uppercase, lowercase, digit, and symbols (1 point each)
- Against a list of common passwords, and for patterns like "password" or "123"
- Input is hidden with getpass so the password never shows on screen

## Python concepts practiced
for loops, if/elif/else, dictionaries, lists, the 'in' operator
Password to check: 
example output:

## Run it
```
python3 checker.py
```

## Example output
```
Password to check:
[FAIL] At least 12 characters
[FAIL] Uppercase letter
[PASS] Lowercase letter
[FAIL] Digit
[FAIL] Symbol
Password score: 1/5
[WARN] Contains a common pattern ('password' or '123').
[WARN] This password is on the common passwords list.
Rating: Weak
```