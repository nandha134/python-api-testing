import requests

url = "https://jsonplaceholder.typicode.com/users/1"

payload = {
    "id": 1,
    "name": "Nandha Updated",
    "username": "nandha123",
    "email": "nandha.updated@example.com"
}

response = requests.put(url, json=payload)

print(response.status_code)
print(response.json())