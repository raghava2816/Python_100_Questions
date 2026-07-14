import string
import random
def generate_OTP(length):
    characters = string.digits
    otp = ''.join(random.choice(characters) for _ in range(length))
    return otp
length = int(input("Enter OTP length: "))
print(generate_OTP(length))