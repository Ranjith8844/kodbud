import re

print("===== Password Strength Checker =====")

password = input("Enter your password: ")

# Check conditions
length = len(password) >= 8
uppercase = re.search(r"[A-Z]", password)
number = re.search(r"[0-9]", password)
special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

print("\nPassword Analysis")
print("------------------")

if length:
    print("✔ Minimum length (8 characters)")
else:
    print("✘ Password must be at least 8 characters long")

if uppercase:
    print("✔ Contains an uppercase letter")
else:
    print("✘ Missing an uppercase letter")

if number:
    print("✔ Contains a number")
else:
    print("✘ Missing a number")

if special:
    print("✔ Contains a special character")
else:
    print("✘ Missing a special character")

# Final Result
if length and uppercase and number and special:
    print("\nResult: Strong Password 💪")
else:
    print("\nResult: Weak Password ❌")