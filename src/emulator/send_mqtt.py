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
    def create(cls, cmdType: int, equipNo: str, dataArea: Any) -> "SendMqtt":
        if isinstance(dataArea, BaseModel):
            dataArea = dataArea.model_dump()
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


class Status(BaseModel):
    report_type: int = 1
    mode: int = 111729
    run_status: int = 2
    slaver_stat: int = 4
    elecnet_state: int = 0
    fhpSn: list[str]
    infi_status: list[int] = [0, 0, 0]
    pe_stat: list[int] = [8, 8, 8]
    bms_work: list[int] = [5, 7, 7]
    bms_heat_state: list[int] = [0, 0, 0]
    p_uti: float
    p_sun: float
    p_gen: float
    p_fhp: float
    p_load: float
    kwh_uti_in: float
    kwh_uti_out: float
    kwh_sun: float
    kwh_gen: float
    kwhV2l: float
    kwh_fhp_di: float
    kwh_fhp_chg: float
    kwh_load: float
    soc: float = 96.491
    fhpSoc: list[float]
    fhpPower: list[float]
    t_amb: int = 12
    main_sw: list[int] = [0, 0, 0]
    pro_load: list[int] = [0, 0, 0]
    connType: int = 3
    signal: int = 35
    wifiSignal: int = 100
    genStat: int = 1
    kwhSolarLoad: int = 0
    kwhGridLoad: int = 1122
    kwhFhpLoad: int = 1374
    kwhGenLoad: int = 0
    remoteSolarEn: int = 0
    solarPower: int = 0
    remoteSolar1Power: int = 0
    remoteSolar2Power: int = 0
    DSPNEMPVPower: int = 0
    BFPVApboxRelay: int = 0
    batOutGrid: int = 0
    soOutGrid: int = 0
    soChBat: int = 0
    gridChBat: float = 6.241
    genChBat: int = 0
    sinHTemp: int = 149
    sinLTemp: int = 141
    name: str = "Time-of-Use"
    electricity_type: int = 1
    gridPhaseConSet: int = 0
    v2lModeEnable: int = 0
    v2lRunState: int = 0
    kwhIqLoadGen: int = 0
    mPanPv1Power: int = 0
    mPanPv1Wh: int = 0
    mPanPv2Power: int = 0
    mPanPv2Wh: int = 0
    mpptAllPower: int = 0
    mpptActPower: list[int] = [0, 0, 0]
    mpptSta: list[int] = [0, 0, 0]
    proximalSolarWh: int = 0
    remoteSolar1Wh: int = 0
    remoteSolar2Wh: int = 0
    remoteSolar3Wh: int = 0
    meterkitPvWh: int = 0
    secondaryPvWh: int = 0
    mpptWh: int = 0
    acPower: float = 0.414
    aggAcPvPower: float = -0.005
    kwhV2lToFhp: int = 0
    kwhV2lToHome: int = 0


def _203(user: LoginUser, req: SendMqtt) -> SendMqttResponse:
    """Handle cmdType 203 (status)."""
    gateway = user.gateway(req.equipNo)
    return SendMqttResponse(
        result=SendMqtt.create(
            cmdType=201,
            equipNo=req.equipNo,
            dataArea=Status(
                fhpSn=[ap.id for ap in gateway.aPower],
                p_uti=gateway.stats.p_uti,
                p_sun=gateway.stats.p_sun,
                p_gen=gateway.stats.generator.p_gen,
                p_fhp=gateway.stats.p_fhp,
                p_load=gateway.stats.p_load,
                kwh_uti_in=gateway.stats.totals.kwh_uti_in,
                kwh_uti_out=gateway.stats.totals.kwh_uti_out,
                kwh_sun=gateway.stats.totals.kwh_sun,
                kwh_gen=gateway.stats.totals.kwh_gen,
                kwhV2l=gateway.stats.totals.kwhV2l,
                kwh_fhp_di=gateway.stats.totals.kwh_fhp_di,
                kwh_fhp_chg=gateway.stats.totals.kwh_fhp_chg,
                kwh_load=gateway.stats.totals.kwh_load,
                fhpSoc=[100.0 for ap in gateway.aPower],
                fhpPower=[0.0 for ap in gateway.aPower],
            ),
        )
    )


class Schedule(BaseModel):
    mode: int = 2
    repeat: list[int] = [0, 0, 0, 0, 0, 0, 0]
    cycleInterval: int = 15
    nextCycleStart: str = ""
    nextCycleEnd: str = ""


class SmartSwitch(BaseModel):
    index: int
    name: str
    socThreshold: int = 20
    openAction: int
    openStatus: int = 0
    schedule: Schedule = Schedule()


class SmartCircuitsSettings(BaseModel):
    opt: int
    merge: list[int]
    smartSwitch: list[SmartSwitch]


def _387(user: LoginUser, req: SendMqtt) -> SendMqttResponse:
    """Handle cmdType 387 (SmartCircuits basic info)."""
    opt = req.dataArea.get("opt", None)
    if opt != 0:
        raise HTTPException(400, detail="Not implemented: setting SmartCircuits")

    gateway = user.gateway(req.equipNo)
    if not gateway.stats.circuits.sn:
        raise HTTPException(400, detail="SmartCircuits not installed")

    return SendMqttResponse(
        result=SendMqtt.create(
            cmdType=388,
            equipNo=req.equipNo,
            dataArea=SmartCircuitsSettings(
                opt=0,
                merge=[1, 2] if gateway.stats.circuits.merged else [0, 0],
                smartSwitch=[
                    SmartSwitch(
                        index=i + 1,
                        name=gateway.stats.circuits.name[i],
                        openAction=gateway.stats.circuits.pro_load[i],
                    )
                    for i in range(3)
                ],
            ),
        )
    )


class SmartSwitchData(BaseModel):
    index: int
    volt: int = 0
    power: int = 0
    current: int = 0
    exportEnergy: int = 0
    importEnergy: int = 0
    openStatus: int = 0
    sPower: int = 0
    circuitSwRsn: int = 1
    cutoffPower: int = 0
    singleTimeEng: int = 0


class Switches(BaseModel):
    opt: int
    gridSwitchStatus: int = 1
    genStatus: int
    gridVoltCheck: int = 3
    currentSoc: float
    smartSwitchData: list[SmartSwitchData] = []


def _389(user: LoginUser, req: SendMqtt) -> SendMqttResponse:
    """Handle cmdType 387 (SmartCircuits basic info)."""
    opt = req.dataArea.get("opt", None)
    if opt != 0:
        raise HTTPException(400, detail="Not implemented: setting Switches")

    gateway = user.gateway(req.equipNo)
    circuits: list[SmartSwitchData] = []
    if gateway.stats.circuits.sn:
        circuits = [SmartSwitchData(index=i + 1) for i in range(3)]

    return SendMqttResponse(
        result=SendMqtt.create(
            cmdType=388,
            equipNo=req.equipNo,
            dataArea=Switches(
                opt=0,
                genStatus=gateway.stats.generator.genStat,
                currentSoc=96.491,
                smartSwitchData=circuits,
            ),
        )
    )


_handler = {
    203: _203,
    387: _387,
    389: _389,
}


@router.post("/sendMqtt")
async def sendMqtt(
    user: LoginUser,
    req: SendMqtt,
) -> SendMqttResponse:
    """A utility endpoint for low-level data."""

    opt = req.dataArea.get("opt", None)
    if not opt in [None, 0, 1]:
        raise HTTPException(400, detail="Bad 'opt'")

    try:
        return _handler[req.cmdType](user, req)
    except KeyError:
        raise HTTPException(500, detail=f"Unknown cmdType {req.cmdType}")
