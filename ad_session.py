import requests
url = "https://httpbin.org/cookies/set/session_id/abc123"
sessions = requests.Session()
sessions.headers.update({
    "Accept" : "application/json",
})
response = sessions.get(url)
print(response.status_code)
data = response.json()
print(data) 
print(sessions.cookies)

url_2 = "https://httpbin.org/cookies"
response2 = sessions.get(url_2)
print(response2.status_code)
data2 = response2.json()
print(data2) 
print(response2.cookies)