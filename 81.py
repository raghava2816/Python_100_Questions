import string
import secrets
def generate_passwords(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    passwords = ''.join(secrets.choice(characters) for _ in range(length))
    return passwords
length = int(input("Enter length of password: "))
print(generate_passwords(length))