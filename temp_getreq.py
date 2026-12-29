import requests
url = "https://dummyjson.com/users"
response = requests.get(url)
assert response.status_code == 200
data = response.json()
assert isinstance(data,dict)
assert "users" in data
assert isinstance(data["users"],list)
assert len(data["users"]) >=1

for user in data["users"]:
    assert "id" in user
    assert "firstName" in user 
    assert isinstance(user["id"],int)
    assert isinstance(user["firstName"],str)
    assert "address" in user
    assert isinstance(user["address"],dict)
    assert "city" in user["address"]
    assert isinstance(user["address"]["city"],str)


assert "application/json" in response.headers["Content-Type"]
assert response.elapsed.total_seconds() < 2
assert isinstance(data["total"],int)
assert isinstance(data["skip"],int)
assert isinstance(data["limit"],int)