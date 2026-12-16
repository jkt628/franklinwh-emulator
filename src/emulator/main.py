import asyncio

from fastapi import FastAPI
from hypercorn.asyncio import serve
from hypercorn.config import Config

from emulator import LoginTokenAuth, api_energy, bump, hes_gateway, logout


async def async_main():
    config = Config()
    config.bind = ["0:4443"]
    config.certfile = "energy.franklinwh.com.crt"
    config.keyfile = "energy.franklinwh.com.key"
    # client generally polls every minute, so 2 polls plus some grace period
    config.keep_alive_timeout = 2 * 60 + 5

    app = FastAPI()
    app.include_router(api_energy.router, dependencies=[LoginTokenAuth])
    app.include_router(hes_gateway.router)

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
