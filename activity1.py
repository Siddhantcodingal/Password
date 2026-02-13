import string
import random

def generate_random_password(length=10):
    characters = string.ascii_letters
    password = ''.join(random.choice(characters) for i in range(length))
    return password


password = generate_random_password(8)
print(f"Generated password: {password}")