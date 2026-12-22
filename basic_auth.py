import requests

url = "https://httpbin.org/basic-auth/dharsh/test123"

response = requests.get(url,auth=("dharsh","test123"))

print(response.status_code)
print(response.json())