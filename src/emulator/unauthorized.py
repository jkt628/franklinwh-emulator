class IncorrectPasswordException(Exception):
    def __init__(self, message: str = "Account or password error!") -> None:
        self.message = message


class InvalidTokenException(Exception):
    def __init__(self, message: str = "gateway:invalid token!") -> None:
        self.message = message
