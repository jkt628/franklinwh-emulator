import asyncio

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from hypercorn.asyncio import serve
from hypercorn.config import Config

from emulator import (
    IncorrectPasswordException,
    InvalidTokenException,
    LoginTokenAuth,
    Response,
    api_energy,
    bump,
    hes_gateway,
    logout,
)


async def async_main():
    config = Config()
    config.bind = ["[::]:4443"]
    config.certfile = "energy.franklinwh.com.crt"
    config.keyfile = "energy.franklinwh.com.key"
    # client generally polls every minute, so 2 polls plus some grace period
    config.keep_alive_timeout = 2 * 60 + 5

    app = FastAPI()
    app.include_router(api_energy.router, dependencies=[LoginTokenAuth])
    app.include_router(hes_gateway.router)

    @app.exception_handler(IncorrectPasswordException)
    async def incorrectPassword(
        request: Request, e: IncorrectPasswordException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=200,
            content=Response(
                code=400, message=e.message, result=None, success=False
            ).model_dump(),
        )

    @app.exception_handler(InvalidTokenException)
    async def invalidToken(request: Request, e: InvalidTokenException) -> JSONResponse:
        return JSONResponse(
            status_code=200, content={"code": 401, "message": e.message, "data": None}
        )

    await asyncio.wait(
        [
            asyncio.create_task(bump()),
            asyncio.create_task(logout()),
            asyncio.create_task(serve(app, config)),  # pyright: ignore[reportArgumentType]
        ],
        return_when=asyncio.FIRST_COMPLETED,
    )


def main():
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
