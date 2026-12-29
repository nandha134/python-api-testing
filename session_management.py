import requests
url = "https://httpbin.org/cookies/set/user/nandha"
url_2 = "https://httpbin.org/cookies"
with requests.Session() as session:
    session.headers.update({
        "Accept" : "application/json"
    })
    response = session.get(url)
    data = response.json()
    print(data)
    response_2 = session.get(url_2)
    data_2 = response_2.json()
    result = session.cookies
    assert response.status_code == 200
    assert response_2.status_code == 200
    print(result)

    assert data["cookies"]["user"] == "nandha"
    assert result["user"] == "nandha"



