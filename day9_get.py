import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

data = response.json()
print(response.status_code)
print(json.dumps(data, indent=4))
print(data[0]["email"])
print(data[2]["name"])
print(data[4]["username"])
if response.status_code == 200:
    print("API request successfull")
else:
    print("API request unsuccessfull")