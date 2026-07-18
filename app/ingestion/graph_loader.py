from app.repositories.graph_repository import graph_repository


def load_movie_graph(movie):
    query = """

    MERGE (m:Movie {title:$title})

    ON CREATE SET
        m.year=$year

    MERGE (d:Director {name:$director})

    MERGE (m)-[:DIRECTED_BY]->(d)

    WITH m

    UNWIND $actors AS actor

    MERGE (a:Actor {name:actor})

    MERGE (m)-[:ACTED_IN]->(a)

    """

    graph_repository.run(query, movie)
