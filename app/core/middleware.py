import time
import uuid
import logging
from fastapi import FastAPI, Request

logger = logging.getLogger("api")


def register_middleware(app: FastAPI):

    @app.middleware("http")
    async def request_context_middleware(request: Request, call_next):

        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        request.state.request_id = request_id

        start = time.perf_counter()

        response = await call_next(request)

        duration = time.perf_counter() - start

        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time"] = f"{duration:.4f}"

        logger.info(
            f"[{request_id}] {request.method} {request.url.path} {duration:.4f}s"
        )

        return response