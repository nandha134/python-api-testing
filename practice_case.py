import requests
import pytest

url = "https://practise.assertqa.com/api/register"

test_cases = [
    {
        "payload": {
            "name": "Nandha",
            "email": "invalid-email",
            "password": "Test123!"
        },
        "expected_status": 422,
        "error": "email must be a valid email address"
    },
    {
        "payload": {
            "name": "",
            "email": "nandha@example.com",
            "password": "Test123!"
        },
        "expected_status": 422,
        "error": "name is required"
    },
    {
        "payload": {
            "name": "Nandha",
            "email": "nandha@example.com",
            "password": "Tt1!"
        },
        "expected_status": 422,
        "error": "password must be at least 8 characters long"
    },
    {
        "payload": {
            "name": "Nandha",
            "email": "nandha@example.com",
            "password": "test123!"
        },
        "expected_status": 422,
        "error": "password must contain at least one uppercase letter"
    },
    {
        "payload": {
            "name": "Nandha",
            "email": "nandha@example.com",
            "password": "TEST123!"
        },
        "expected_status": 422,
        "error": "password must contain at least one lowercase letter"
    },
    {
        "payload": {
            "name": "Nandha",
            "email": "nandha@example.com",
            "password": "Testtest!"
        },
        "expected_status": 422,
        "error": "password must contain at least one number"
    },
    {
        "payload": {
            "name": "Nandha",
            "email": "nandha@example.com",
              "password": "Test1234"
        },
        "expected_status": 422,
        "error": "password must contain at least one special character"
    }
    
]


@pytest.mark.parametrize("case", test_cases)
def test_invalid_registration(case):
    response = requests.post(url, json=case["payload"])

    data = response.json()

    assert response.status_code == case["expected_status"]
    assert [case["error"]]== data["details"]