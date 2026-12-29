import uuid
import random
def generate_user_data():
    email = uuid.uuid4()
    age = random.randint(18,60)
    return {
        "name" : "nandha",
        "age" : age,
        "email" : f"nandha_{email}@gmail.com"
    }

user_1 = generate_user_data()
user_2 = generate_user_data()
print(user_1)
print(user_2)
