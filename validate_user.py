import requests
url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

data = response.json()

assert data["id"] == 1
assert data["username"] == "Bret"
assert response.status_code == 200
print(response.status_code,"Test passed")
