class InfrastructureError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class DatabaseError(InfrastructureError):
    pass


class RedisConnectionError(InfrastructureError):
    pass


class KafkaTimeoutError(InfrastructureError):
    pass


class GrpcUnavailableError(InfrastructureError):
    pass
