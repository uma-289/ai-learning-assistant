"""Starts the FastAPI application."""

import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from backend.errors import AppError
from backend.routes import router


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Learning Assistant API")

app.include_router(router)


@app.get("/")
def health():
    return {"status": "ok"}


@app.exception_handler(AppError)
def handle_app_error(request: Request, error: AppError):
    return JSONResponse(
        status_code=error.status_code,
        content={"detail": error.message},
    )


@app.exception_handler(Exception)
def handle_unknown_error(request: Request, error: Exception):
    logger.exception("Unexpected error")

    return JSONResponse(
        status_code=500,
        content={"detail": "Something went wrong on server."},
    )