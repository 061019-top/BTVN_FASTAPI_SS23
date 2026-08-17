import time
import uuid
from typing import Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        request_id = str(uuid.uuid4())
        start = time.perf_counter()

        response = await call_next(request)

        process_time = round((time.perf_counter() - start) * 1000, 3)

        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time"] = f"{process_time}ms"

        print(
            f"[request_id={request_id}] method={request.method} path={request.url.path} "
            f"status={response.status_code} process_time={process_time}ms"
        )
        return response
