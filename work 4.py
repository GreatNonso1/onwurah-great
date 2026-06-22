#assigment no 4
#robust password & username vailator
def validate_credentials(username, password):
    result = {
        "username_valid": True,
        "password_valid": True,
        "errors": []
    }

    # Username checks
    if len(username) < 6:
        result["username_valid"] = False
        result["errors"].append("Username must be at least 6 characters long.")

    if " " in username:
        result["username_valid"] = False
        result["errors"].append("Username must not contain spaces.")

    if not username[0].isalpha():
        result["username_valid"] = False
        result["errors"].append("Username must start with a letter.")

    # Password checks
    uppercase = 0
    lowercase = 0
    digits = 0
    special = 0

    for char in password:
        if char.isupper():
            uppercase += 1
        elif char.islower():
            lowercase += 1
        elif char.isdigit():
            digits += 1
        else:
            special += 1

    if len(password) < 8:
        result["password_valid"] = False
        result["errors"].append("Password must be at least 8 characters long.")

    if uppercase == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain at least one uppercase letter.")

    if lowercase == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain at least one lowercase letter.")

    if digits == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain at least one digit.")

    if special == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain at least one special character.")

    return result


def generate_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Make the password at least 8 characters long.")

    if not any(c.isupper() for c in password):
        suggestions.append("Add at least one uppercase letter.")

    if not any(c.islower() for c in password):
        suggestions.append("Add at least one lowercase letter.")

    if not any(c.isdigit() for c in password):
        suggestions.append("Add at least one digit.")

    if not any(not c.isalnum() for c in password):
        suggestions.append("Add at least one special character.")

    if not suggestions:
        suggestions.append("Password is strong.")

    return suggestions


# Test data
usernames = [
    "rejoi1",
    "great2",
    "dave#r",
    "wizer33",
    "bobo3#",
    "naza@33"
]

passwords = [
    "Amazon1@",
    "quest2!",
    "Chino2#a",
    "Emma33$p",
    "Pololooa",
    "Agata34@"
]

# Test 6 combinations
for i in range(6):
    
    print("")
    print(" + = * 50")
    print(f"Test {i + 1}")
    print("Username:", usernames[i])
    print("Password:", passwords[i])

    result = validate_credentials(usernames[i], passwords[i])

    print("Validation Result:")
    print(result)

    if not result["password_valid"]:
        print("Suggestions:")
        for tip in generate_suggestions(passwords[i]):
            print("-", tip)