import json
import time
import zlib
from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from emulator import LoginUser, Response

router = APIRouter()


class SendMqtt(BaseModel):
    lang: str = "EN_US"
    cmdType: int
    equipNo: str
    type: int = 0
    timeStamp: int
    snno: int = 1
    len: int
    crc: str
    dataArea: Any = Field(default_factory=dict)

    @classmethod
    def create(cls, cmdType: int, equipNo: str, dataArea: dict[str, Any]) -> "SendMqtt":
        raw = json.dumps(dataArea, separators=(",", ":"))
        blob = raw.encode("utf-8")
        crc = f"{zlib.crc32(blob):08X}"
        return cls(
            cmdType=cmdType,
            equipNo=equipNo,
            timeStamp=int(time.time()),
            len=len(blob),
            crc=crc,
            dataArea=raw,
        )


SendMqttResponse = Response[SendMqtt]


@router.post("/sendMqtt")
async def sendMqtt(
    user: LoginUser,
    req: SendMqtt,
) -> SendMqttResponse:
    """A utility endpoint for low-level data."""

    opt = req.dataArea.get("opt", None)
    if not opt in [None, 0, 1]:
        raise HTTPException(400, detail="Bad opt")

    match req.cmdType:
        case 203:
            # status
            return SendMqttResponse(
                result=SendMqtt.create(cmdType=201, equipNo=req.equipNo, dataArea={})
            )

        case _:
            raise NotImplementedError
