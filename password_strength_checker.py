import re

def check_password_strength(password):
    strength = 0
    feedback = []

    # Length
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append('password needs to be a minimum of 8 characters')

    # Uppercase
    if re.search(r'[A-Z]', password):
        strength += 1
    else:
        feedback.append('password must contain an uppercase letter')

    # Lowercase
    if re.search(r'[a-z]', password):
        strength += 1
    else:
        feedback.append('password must contain a lowercase letter')

    # Special characters (anything that isn't a letter or digit)
    if re.search(r'[^A-Za-z0-9]', password):
        strength += 1
    else:
        feedback.append('password must contain a special character')

    # Digits
    if re.search(r'[0-9]', password):
        strength += 1
    else:
        feedback.append('password must contain a digit')

    if strength == 5:
        return 'strong password'
    elif strength >= 3:
        return f"medium password. suggestions: {', '.join(feedback)}"
    else:
        return f"weak password. suggestions: {', '.join(feedback)}"

password = input('enter your password: ')
result = check_password_strength(password)
print(result)
