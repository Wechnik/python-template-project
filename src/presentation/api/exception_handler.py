from collections.abc import Callable, Coroutine
from typing import Any

from fastapi import Request, status
from fastapi.responses import JSONResponse, Response

from src.config.exception import BaseExceptionError


async def internal_server_error_exception_handler(_: Request, __: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "INTERNAL SERVER ERROR"},
    )


def handler(status_code: int) -> Callable[..., Coroutine[Any, Any, JSONResponse]]:
    async def error(_: Request, exc: BaseExceptionError) -> JSONResponse:
        return JSONResponse(
            status_code=status_code,
            content={"detail": exc.detail},
        )

    return error


exception_handlers: (
    dict[
        int | type[Exception],
        Callable[[Request, Any], Coroutine[Any, Any, Response]],
    ]
    | None
) = {
    status.HTTP_500_INTERNAL_SERVER_ERROR: internal_server_error_exception_handler,
    BaseExceptionError: internal_server_error_exception_handler,
}
