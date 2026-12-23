from api.api_client import APIClient

def test_create_user(base_url):
    url = f"{base_url}/users"
    client = APIClient()
    payload = {
    "name": "Nandha",
    "username": "nandha123",
    "email": "nandha@example.com"
}
    response = client.post(url,payload)

    assert response.status_code == 201
    data = response.json()

    assert data["name"] == payload["name"]