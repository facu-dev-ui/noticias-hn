import requests

respuesta = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json")

ids = respuesta.json()
top3 = ids[:3]

for id in top3:
    noticia = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{id}.json").json()
    print(noticia['title'])
    print(noticia['url'])
    print()