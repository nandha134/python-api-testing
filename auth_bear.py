import requests
def make_request(url, access_token):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    response = requests.get(url, headers=headers)

    return response

login_url = "https://dummyjson.com/auth/login"

credentials = {
    "username": "emilys",
    "password": "emilyspass"
}

response = requests.post(login_url, json=credentials)
response.raise_for_status()

token_data = response.json()

access_token = token_data["accessToken"]
refresh_token = token_data["refreshToken"]

print("Access token:", access_token)
print("Refresh token:", refresh_token)


refresh_credentials = {
    "refreshToken": refresh_token,
    "expiresInMins": 30
}
refresh_url = "https://dummyjson.com/auth/refresh"
new_response = requests.post(refresh_url,json=refresh_credentials)
new_response.raise_for_status()
new_token = new_response.json()
new_access = new_token["accessToken"]
new_refresh = new_token["refreshToken"]

print("New access token :",new_access)
print("New refresh token :",new_refresh)


with requests.Session() as session:
    session.headers.update({
        "Accept": "application/json",
        "Authorization": f"Bearer {new_access}"
    })

    user_response = session.get("https://dummyjson.com/auth/me")
    response = make_request("https://dummyjson.com/auth/me",new_access)

    print(response.status_code)
    print(response.json())
    user_response.raise_for_status()

    print(user_response.json())