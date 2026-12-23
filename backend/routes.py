"""The API endpoints: the addresses the frontend can call."""

from fastapi import APIRouter, Depends, File, Header, UploadFile

from backend import config, rag_pipeline
from backend.errors import AppError
from backend.schemas import ChatRequest, StudyRequest
from backend.vector_store import delete_store, get_store


def check_secret(x_app_secret: str = Header(default="")) -> None:
    """Blocks strangers from using your free API limit."""
    if config.APP_SECRET and x_app_secret != config.APP_SECRET:
        raise AppError("Not allowed.", 401)


router = APIRouter(prefix="/api", dependencies=[Depends(check_secret)])

SessionId = Header(..., alias="X-Session-Id", min_length=8, max_length=64)


@router.post("/documents")
def upload(files: list[UploadFile] = File(...), session_id: str = SessionId):
    results = []

    for file in files[:5]:
        name = file.filename or "document.pdf"

        try:
            data = file.file.read(config.MAX_FILE_MB * 1024 * 1024 + 1)
            count = rag_pipeline.add_document(session_id, name, data)

            results.append({
                "name": name,
                "ok": True,
                "message": f"{count} chunks stored",
            })

        except AppError as error:
            results.append({
                "name": name,
                "ok": False,
                "message": error.message,
            })

    return {"results": results}


@router.get("/documents")
def list_documents(session_id: str = SessionId):
    return {"documents": get_store(session_id).document_names()}


@router.delete("/documents")
def clear_documents(session_id: str = SessionId):
    delete_store(session_id)
    return {"message": "All documents removed."}


@router.post("/chat")
def chat(request: ChatRequest, session_id: str = SessionId):
    history = [message.model_dump() for message in request.history]

    return rag_pipeline.answer_question(
        session_id,
        request.question,
        history,
        request.style,
    )


@router.post("/study")
def study(request: StudyRequest, session_id: str = SessionId):
    text = rag_pipeline.study_task(session_id, **request.model_dump())
    return {"result": text}