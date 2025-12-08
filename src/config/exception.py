from typing import Any


class BaseExceptionError(Exception):
    def __init__(
        self,
        status_code: int,
        detail: str | dict[str, Any] | None = None,
    ) -> None:
        self.status_code = status_code
        self.detail = detail or {}
        super().__init__(detail)
