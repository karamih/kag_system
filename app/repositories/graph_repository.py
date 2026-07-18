from neo4j import GraphDatabase

from app.core.config import settings


class GraphRepository:

    def __init__(self):
        self.driver = GraphDatabase.driver(
            settings.NEO4J_URI,
            auth=(settings.NEO4J_USER, settings.NEO4J_PASS)
        )

    def run(self, query: str, params: dict | None = None):
        with self.driver.session() as session:
            result = session.run(query, params or {})

            return [record.data() for record in result]

    def close(self):
        self.driver.close()

    def get_graph_context(self, movie_title):
        query = """
        MATCH (m:Movie {title: $title})
        OPTIONAL MATCH (m)-[:DIRECTED_BY]->(d)
        OPTIONAL MATCH (m)-[:ACTED_IN]->(a)
        RETURN m.title as title, d.name as director, collect(a.name) as actors
        """

        return self.run(query, {"title": movie_title})


graph_repository = GraphRepository()
