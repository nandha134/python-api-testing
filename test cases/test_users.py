import pytest
import requests

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.mark.parametrize("user_id",[1,2,3,4,5])

def test_get_user(base_url,user_id):
    url = f"{base_url}/users/{user_id}"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200
    assert user_id == data["id"]

