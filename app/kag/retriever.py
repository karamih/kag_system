from app.repositories.vector_repository import vector_repository
from app.repositories.graph_repository import graph_repository


def hybrid_retrieve(query, movie_title=None):
    vector_context = vector_repository.search(query)

    graph_context = []
    if movie_title:
        graph_context = graph_repository.get_graph_context(movie_title)

    return {
        "vector_context": vector_context,
        "graph_context": graph_context
    }
