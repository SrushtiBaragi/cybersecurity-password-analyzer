import re
import string
import time

def check_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if re.search("[A-Z]", password):
        score += 1
    if re.search("[a-z]", password):
        score += 1
    if re.search("[0-9]", password):
        score += 1
    if re.search("[@#$%&*!]", password):
        score += 1

    if score <= 2:
        return "Weak ❌"
    elif score == 3:
        return "Moderate ⚠️"
    elif score == 4:
        return "Strong ✅"
    else:
        return "Very Strong 🔥"

def brute_force(password):
    chars = string.ascii_lowercase + string.digits
    tries = 0
    start = time.time()

    for c1 in chars:
        for c2 in chars:
            for c3 in chars:
                attempt = c1 + c2 + c3
                tries += 1
                if attempt == password:
                    end = time.time()
                    print("\n🔓 Brute-force successful!")
                    print("Password:", attempt)
                    print("Attempts:", tries)
                    print("Time:", round(end - start, 2), "seconds")
                    return
    print("❌ Password not cracked (too strong)")

password = input("Enter password: ")
strength = check_strength(password)
print("\nPassword strength:", strength)

if strength == "Weak ❌" and len(password) == 3:
    choice = input("Do you want to simulate brute-force attack? (y/n): ")
    if choice.lower() == 'y':
        brute_force(password)
else:
    print("✅ Password is safe from simple brute-force attacks.")
