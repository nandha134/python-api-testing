import uuid
import pytest
import random
import requests
import json

#load json file into python
with open("test_data.json","r") as file:
        test_data = json.load(file)
        print(type(test_data))
        print(test_data[0]["firstName"])

#fixture for user data
@pytest.fixture
def user_data():
    age = random.randint(18,60)
    email = uuid.uuid4()
    data = {
        "firstName" : "Nandha",
        "age" :  age,
        "email" : f"nandha_{email}@gmail.com"
    }
    url = "https://dummyjson.com/users/add"
    response = requests.post(url,json=data)
    data_response = response.json()
    request_id = data_response["id"]
    print(request_id)
    assert response.status_code == 201
    print("Test data setup")

    yield data,request_id

    delete_url = f"https://dummyjson.com/users/{request_id}"
    delete_response = requests.delete(delete_url)
    print(delete_response.json())
    print("Test data cleanup")

#test 1
def test_user_data(user_data):
    data,request_id = user_data
    print(request_id)

#test 2
@pytest.mark.parametrize("user",test_data)
def test_email_data(user):
    add_url = "https://dummyjson.com/users/add"
    response = requests.post(add_url,json=user)
    print(response.status_code)
    data = response.json()
    assert data["firstName"] == user["firstName"]
    assert response.status_code == 201
    assert data["email"] == user["email"]
