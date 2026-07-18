from app.repositories.vector_repository import vector_repository


def load_movie_vector(movie):
    text = f"""

    Movie:
    {movie["title"]}

    Year:
    {movie["year"]}

    Director:
    {movie["director"]}

    Actors:
    {", ".join(movie["actors"])}

    Plot:
    {movie["plot"]}

    """

    vector_repository.add_document(movie["id"], text)
