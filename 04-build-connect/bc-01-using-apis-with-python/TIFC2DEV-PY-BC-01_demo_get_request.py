import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print(response.status_code)

if response.status_code == 200:
    data = response.json()

    print(type(data))       # list
    print(data[0])          # first post as a dict

    print(data[0]["title"])
    print(data[0]["userId"])

    for post in data[:5]:
        print(post["title"])
