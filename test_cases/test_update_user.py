from api.api_client import APIClient

def test_update_user(base_url):
    url = f"{base_url}/users/1"
    client = APIClient()
    payload = {
    "name": "Nk",
    "username": "nk123",
    "email": "nk@example.com"
    }
    response = client.put(url,payload)

    assert response.status_code == 200
    data = response.json()
    print(data)
    assert data["name"] == payload["name"]

def test_patch_user(base_url):
    url = f"{base_url}/users/1"
    client = APIClient()
    payload = {
    "email": "examplee@example.com"
    }
    response = client.patch(url,payload)

    assert response.status_code == 200
    data = response.json()
    print(data)
    assert data["email"] == payload["email"]