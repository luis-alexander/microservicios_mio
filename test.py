import requests

def request_info():
    url = 'http://localhost:8080/info'
    response = requests.get(url)
    return response.json()

def request_auth():
    url = 'http://localhost:8080/auth'
    data = {
        'pin':45435,
        'key':'edgsh'
    }

    response = requests.post(url,json=data)
    return response.json()