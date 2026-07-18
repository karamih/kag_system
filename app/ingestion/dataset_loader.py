import json


def load_movies():
    with open("app/data/movies.json") as f:
        return json.load(f)
