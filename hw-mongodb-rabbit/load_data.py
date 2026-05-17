import json

import connect
from models import Author, Quote


def clear_collections():
    Quote.drop_collection()
    Author.drop_collection()
    print("Collections cleared")


def load_data():
    with open("data/authors.json", "r", encoding="utf-8") as f:
        authors = json.load(f)

    with open("data/quotes.json", "r", encoding="utf-8") as f:
        quotes = json.load(f)

    author_map = {}

    for a in authors:
        author = Author(**a).save()
        author_map[a["fullname"]] = author

    for q in quotes:
        Quote(
            tags=q["tags"],
            author=author_map[q["author"]],
            quote=q["quote"],
        ).save()

    print(f"Loaded {len(authors)} authors and {len(quotes)} quotes")


if __name__ == "__main__":
    clear_collections()
    load_data()
