import random
import string

def generate_password(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

def check_strength(password):
    score = 0
    
    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def suggest(password):
    suggestions = []
    if len(password) < 8:
        suggestions.append("Use at least 8 characters")
    if not any(c.isupper() for c in password):
        suggestions.append("Add uppercase letters")
    if not any(c.isdigit() for c in password):
        suggestions.append("Include numbers")
    if not any(c in string.punctuation for c in password):
        suggestions.append("Add special characters")
    
    return suggestions

while True:
    print("\n--- PASSWORD TOOL ---")
    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")
    
    choice = input("Enter choice: ")

    if choice == '1':
        length = int(input("Enter password length: "))
        pwd = generate_password(length)
        print("Generated Password:", pwd)

    elif choice == '2':
        pwd = input("Enter password: ")
        strength = check_strength(pwd)
        print("Strength:", strength)
        
        tips = suggest(pwd)
        if tips:
            print("Suggestions:")
            for t in tips:
                print("-", t)

    elif choice == '3':
        print("Exiting...")
        break

    else:
        print("Invalid choice")