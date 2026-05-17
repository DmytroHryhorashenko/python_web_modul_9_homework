import json

import connect
from models import Author, Quote


def load_authors():
    with open("data/authors.json", encoding="utf-8") as f:
        data = json.load(f)

    for a in data:
        Author(**a).save()


def load_quotes():
    with open("data/quotes.json", encoding="utf-8") as f:
        data = json.load(f)

    for q in data:
        author = Author.objects(fullname=q["author"]).first()
        if author:
            Quote(
                tags=q["tags"],
                quote=q["quote"],
                author=author,
            ).save()


if __name__ == "__main__":
    load_authors()
    load_quotes()
    print("Data loaded")
