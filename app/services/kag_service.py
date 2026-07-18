from app.kag.llm import generate
from app.kag.prompt_builder import build_prompt
from app.kag.retriever import hybrid_retrieve


def ask_kag(query: str, movie_title: str | None = None):
    context = hybrid_retrieve(
        query=query,
        movie_title=movie_title,
    )

    prompt = build_prompt(
        question=query,
        graph_context=context["graph_context"],
        vector_context=context["vector_context"],
    )

    return generate(prompt)
