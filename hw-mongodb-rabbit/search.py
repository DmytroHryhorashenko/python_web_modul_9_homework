import redis

import connect
from models import Author, Quote
r = redis.Redis(host="localhost", port=6379, decode_responses=True)


def search_by_author(name):
    cache_key = f"name:{name}"
    if r.get(cache_key):
        print(r.get(cache_key))
        return

    authors = Author.objects(fullname__iregex=name)
    result = []

    for a in authors:
        quotes = Quote.objects(author=a)
        for q in quotes:
            result.append(q.quote)

    output = "\n".join(result)
    r.set(cache_key, output)
    print(output)


def search_by_tag(tag):
    cache_key = f"tag:{tag}"
    if r.get(cache_key):
        print(r.get(cache_key))
        return

    quotes = Quote.objects(tags__iregex=tag)
    output = "\n".join([q.quote for q in quotes])

    r.set(cache_key, output)
    print(output)


def search_by_tags(tags):
    tags_list = tags.split(",")
    quotes = Quote.objects(tags__in=tags_list)
    print("\n".join([q.quote for q in quotes]))


if __name__ == "__main__":
    while True:
        cmd = input("Enter command: ")

        if cmd == "exit":
            break

        try:
            key, value = cmd.split(":")
        except:
            print("Wrong format")
            continue

        key = key.strip()
        value = value.strip()

        if key == "name":
            search_by_author(value)
        elif key == "tag":
            search_by_tag(value)
        elif key == "tags":
            search_by_tags(value)