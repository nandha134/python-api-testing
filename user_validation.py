import requests

url = "https://jsonplaceholder.typicode.com/users/5"

response = requests.get(url)


data = response.json()
print(data)
print(response.status_code)

assert response.status_code == 200
assert data["id"] == 5
assert data["username"] == "Bret"

print("All tests passed")