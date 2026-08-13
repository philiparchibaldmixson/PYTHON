def is_valid_password(password):
    if len(password) < 8:
        return False
    if not password.isalnum():
        return False
    if sum(1 for ch in password if ch.isdigit()) < 2:
        return False
    return True


password = input("Enter a password: ")

if is_valid_password(password):
    print("Valid password")
else:
    print("Invalid password")
