from src.config.exception import BaseExceptionError


class ApplicationError(BaseExceptionError):
    pass


class NotFoundError(ApplicationError):
    pass


class AlreadyExistsError(ApplicationError):
    pass


class ForbiddenError(ApplicationError):
    pass


class UnauthorizedError(ApplicationError):
    pass
