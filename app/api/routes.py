from fastapi import APIRouter

from app.schemas.ask_schema import AskRequest, AskResponse
from app.services.kag_service import ask_kag

router = APIRouter(
    prefix="/kag",
    tags=["KAG"],
)


@router.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    answer = ask_kag(
        query=request.query,
        movie_title=request.movie_title,
    )

    return AskResponse(
        answer=answer
    )
