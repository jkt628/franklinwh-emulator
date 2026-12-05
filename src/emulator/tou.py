from fastapi import APIRouter
from pydantic import BaseModel

from emulator import LoginUser, Response

# cSpell:words RETC

router = APIRouter(prefix="/tou")


class Mode(BaseModel):
    id: int
    oldIndex: int
    name: str
    soc: int
    maxSoc: int
    minSoc: int
    dischargeDepthSoc: str | None = None
    editSocFlag: bool
    multiSOCFlag: bool
    workMode: int
    socExceedTimerEndTime: str | None = None
    complianceSoc: str | None = None
    delayMinutes: str | None = None
    energyIncentivesType: int
    electricityType: int
    displayFlag: str | None = None
    sdCanEnable: str | None = None
    sdDisableReason: str | None = None
    sdLearningDay: str | None = None
    sdActiveTimeUtc: str | None = None


class TodayVppVo(BaseModel):
    programFlag: str | None = None
    vppStatus: str | None = None
    vppId: str | None = None
    vppFlag: int
    startTime: str | None = None
    endTime: str | None = None
    showVppTipFlag: bool


class VppSocVo(BaseModel):
    vppSoc: int
    vppMinSoc: int
    vppMaxSoc: int
    vppSocDisplayFlag: bool
    vppType: int


class GatewayTouListV2Result(BaseModel):
    currendId: int
    list: list[Mode]
    stromEn: int
    sgipFlag: int
    itcFlag: int
    stopMode: int
    gridChargeEn: int
    touSendStatus: str | None = None
    touAlertMessage: str | None = None
    backupForeverFlag: int
    timerEndTime: str | None = None
    timerEndTimeZero: str | None = None
    timerStartTime: str | None = None
    timerStartTimeZero: str | None = None
    zoneInfo: str
    nextWorkMode: str | None = None
    todayVppVo: TodayVppVo
    tariffSettingFlag: bool
    tariffName: str
    vppSocVo: VppSocVo
    offlineAiDisableFlag: str | None = None
    modeChangeFlag: int


GatewayTouListV2Response = Response[GatewayTouListV2Result]


@router.post("/getGatewayTouListV2")
async def getGatewayTouListV2(
    user: LoginUser, showType: int, gatewayId: str
) -> GatewayTouListV2Response:
    return GatewayTouListV2Response(
        result=GatewayTouListV2Result.model_validate_json(
            """
            {
              "currendId": 111729,
              "list": [
                {
                  "id": 111729,
                  "oldIndex": 3,
                  "name": "RETC - Residential Service for All-Electric Customers, Time of Use with Critical Peak Pricing",
                  "soc": 20.0,
                  "maxSoc": 100.0,
                  "minSoc": 5.0,
                  "dischargeDepthSoc": null,
                  "editSocFlag": true,
                  "multiSOCFlag": false,
                  "workMode": 1,
                  "socExceedTimerEndTime": null,
                  "complianceSoc": null,
                  "delayMinutes": null,
                  "energyIncentivesType": 0,
                  "electricityType": 1,
                  "displayFlag": null,
                  "sdCanEnable": null,
                  "sdDisableReason": null,
                  "sdLearningDay": null,
                  "sdActiveTimeUtc": null
                },
                {
                  "id": 21669,
                  "oldIndex": 2,
                  "name": "Self-Consumption",
                  "soc": 20.0,
                  "maxSoc": 100.0,
                  "minSoc": 5.0,
                  "dischargeDepthSoc": null,
                  "editSocFlag": true,
                  "multiSOCFlag": false,
                  "workMode": 2,
                  "socExceedTimerEndTime": null,
                  "complianceSoc": null,
                  "delayMinutes": null,
                  "energyIncentivesType": 0,
                  "electricityType": 1,
                  "displayFlag": null,
                  "sdCanEnable": null,
                  "sdDisableReason": null,
                  "sdLearningDay": null,
                  "sdActiveTimeUtc": null
                },
                {
                  "id": 31106,
                  "oldIndex": 1,
                  "name": "Emergency Backup",
                  "soc": 100.0,
                  "maxSoc": 100.0,
                  "minSoc": 5.0,
                  "dischargeDepthSoc": null,
                  "editSocFlag": false,
                  "multiSOCFlag": false,
                  "workMode": 3,
                  "socExceedTimerEndTime": null,
                  "complianceSoc": null,
                  "delayMinutes": null,
                  "energyIncentivesType": 0,
                  "electricityType": 1,
                  "displayFlag": null,
                  "sdCanEnable": null,
                  "sdDisableReason": null,
                  "sdLearningDay": null,
                  "sdActiveTimeUtc": null
                }
              ],
              "stromEn": 0,
              "sgipFlag": 1,
              "itcFlag": 1,
              "stopMode": 0,
              "gridChargeEn": 0,
              "touSendStatus": null,
              "touAlertMessage": null,
              "backupForeverFlag": 1,
              "timerEndTime": null,
              "timerEndTimeZero": null,
              "timerStartTime": null,
              "timerStartTimeZero": null,
              "zoneInfo": "America/New_York",
              "nextWorkMode": null,
              "todayVppVo": {
                "programFlag": null,
                "vppStatus": null,
                "vppId": null,
                "vppFlag": 0,
                "startTime": null,
                "endTime": null,
                "showVppTipFlag": false
              },
              "tariffSettingFlag": true,
              "tariffName": "RETC - Residential Service for All-Electric Customers, Time of Use with Critical Peak Pricing",
              "vppSocVo": {
                "vppSoc": 20.0,
                "vppMinSoc": 5.0,
                "vppMaxSoc": 100.0,
                "vppSocDisplayFlag": true,
                "vppType": 1
              },
              "offlineAiDisableFlag": null,
              "modeChangeFlag": 1
            }
            """
        )
    )
