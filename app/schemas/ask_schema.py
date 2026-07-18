from pydantic import BaseModel


class AskRequest(BaseModel):
    query: str
    movie_title: str | None = None


class AskResponse(BaseModel):
    answer: str
