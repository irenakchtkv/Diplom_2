import random
import string


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string


def generate_user_data():
        
    email = f"{generate_random_string(10)}-{random.randint(1, 100)}@example.com"
    password = f"{generate_random_string(6)}{random.randint(1, 100)}"
    name = generate_random_string(5)

    user_data = {
        "email": email,
        'password': password,
        'name': name
    }

    return user_data
