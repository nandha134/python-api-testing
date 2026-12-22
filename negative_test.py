import requests

url = "https://jsonplaceholder.typicode.com/users/9999"

response = requests.get(url)

print(response.status_code)
print(response.json())

assert response.status_code == 404