class PlatformError(Exception):
    def __init__(
        self,
        platform: str,
        message: str,
    ) -> None:
        self.platform = platform
        self.message = message
        super().__init__(message)


class ProfileNotFoundError(PlatformError):
    pass


class PlatformTimeoutError(PlatformError):
    pass


class PlatformUnavailableError(PlatformError):
    pass


class PlatformRateLimitError(PlatformError):
    pass


class PlatformResponseError(PlatformError):
    pass
