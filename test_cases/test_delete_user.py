from api.api_client import APIClient

def test_delete_user(base_url):
    url = f"{base_url}/users/1"
    client = APIClient()
    response = client.delete(url)

    assert response.status_code == 200

    data = response.json()

    print(data)