from api.api_client import APIClient

def test_get_user(base_url):
    url = f"{base_url}/users"
    client = APIClient()
    response = client.get(url)
    data = response.json()
    assert response.status_code == 200
    assert len(data) == 10

def test_get_user_by_id(base_url):
    url = f"{base_url}/users/1"
    client = APIClient()
    response = client.get(url)

    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    assert data["name"] != None

def test_get_user_by_negative_id(base_url):
    url = f"{base_url}/users/9999"
    client = APIClient()
    response = client.get(url)

    data = response.json()

    assert response.status_code == 404
