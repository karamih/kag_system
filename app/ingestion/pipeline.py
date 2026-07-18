from app.ingestion.dataset_loader import load_movies
from app.ingestion.graph_loader import load_movie_graph
from app.ingestion.vector_loader import load_movie_vector


def run_ingestion():
    print("=" * 50)

    print("Starting ingestion...")

    movies = load_movies()

    for movie in movies:
        print(f"Loading {movie['title']}...")

        load_movie_graph(movie)

        load_movie_vector(movie)

    print("Finished.")


if __name__ == "__main__":
    run_ingestion()
