import requests
login_url = "https://dummyjson.com/auth/login"
credentials = {
    "username" : "emilys",
    "password" : "emilyspass",

}
with requests.Session() as session:
    response = session.post(login_url,json=credentials)

    response.raise_for_status()
    token_data = response.json()
    print("Login status:", response.status_code)
    print("Token keys:", token_data.keys())
    print("Refresh token exists:", bool(token_data.get("refreshToken")))
    access_token = token_data["accessToken"]
    refresh_token = token_data["refreshToken"]
    
    print("Access token:",access_token)
    print("Refresh token:",refresh_token)

    refresh_url = "https://dummyjson.com/auth/refresh"
    refresh_credentials = {
        "refreshToken" : refresh_token,
        "expiresInMins" : 30
    }
    refresh_response = session.post(refresh_url,json=refresh_credentials)
    print("Status:", refresh_response.status_code)
    print("Error response:", refresh_response.text)
    refresh_response.raise_for_status()
    new_token_data = refresh_response.json()
    new_access_token = new_token_data["accessToken"]
    new_refresh_token = new_token_data["refreshToken"]
    print("New Access token:",new_access_token)
    print("New Refresh token:",new_refresh_token)
    auth_header = {
        "Accept" : "application/json",
        "Authorization" : f"Bearer {new_access_token}"
    }
    login_url_2 = "https://dummyjson.com/auth/me"
    user_response = session.get(login_url_2,headers=auth_header)
    user_response.raise_for_status()
    print("Https status_code:",user_response.status_code)
    print(user_response.json())