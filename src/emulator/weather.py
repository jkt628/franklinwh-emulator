from fastapi import APIRouter
from pydantic import BaseModel

from emulator import NoneResponse, Response

# cSpell:words Lakeshore

router = APIRouter(prefix="/weather")


class BriefWeatherResult(BaseModel):
    secondaryType: int = 1
    description: str = "Overcast"
    isDayTime: bool = False
    dayIconUrl: str = (
        "https://oms-file.s3.us-west-2.amazonaws.com/weather/overcast_v1.png"
    )
    nightIconUrl: str = (
        "https://oms-file.s3.us-west-2.amazonaws.com/weather/overcast_v1.png"
    )
    thunderFlag: int = 0
    rainFlag: int = 0
    snowyFlag: int = 0
    tempC: float = 8.9
    tempF: float = 48
    sunriseTime: str | None = None
    sunsetTime: str | None = None
    shortForecast: str = "Mostly Cloudy"
    probabilityOfPrecipitation: float = 1.0


BriefWeatherResponse = Response[BriefWeatherResult]


@router.get("/getCurrentBriefWeather")
async def getCurrentBriefWeather(equipNo: str) -> BriefWeatherResponse:
    return BriefWeatherResponse(result=BriefWeatherResult())


@router.get("/getProgressingStormList")
async def getProgressingStormList(equipNo: str) -> NoneResponse:
    return NoneResponse()


class StormEventVOList(BaseModel):
    id: int
    name: str
    openFlag: bool


class TipsMap(BaseModel):
    stormAdvanceBackupTimeIntro: str
    stormNoticeEnableIntro: str
    stormAutoActivateIntro: str
    beforeStormBackupSettingTitle: str
    stormHedgeIntro: str
    stormAskEachTimeIntro: str
    closeStormHedgeTip: str


class StormSettingResult(BaseModel):
    enableStorm: int
    advanceBackupTime: int
    noticeEnable: int
    stormEventVOList: list[StormEventVOList]
    showEventTypeFlag: bool
    tipsMap: TipsMap
    advanceNoticeTime: str | None = None


StormSettingResponse = Response[StormSettingResult]


@router.get("/getStormSetting")
async def getStormSetting(equipNo: str) -> StormSettingResponse:
    return StormSettingResponse(
        result=StormSettingResult.model_validate_json(
            """
            {
              "enableStorm": 0,
              "advanceBackupTime": 180,
              "noticeEnable": 0,
              "stormEventVOList": [
                {
                  "id": 1,
                  "name": "Ashfall",
                  "openFlag": true
                },
                {
                  "id": 2,
                  "name": "Avalanche",
                  "openFlag": true
                },
                {
                  "id": 3,
                  "name": "Blizzard",
                  "openFlag": true
                },
                {
                  "id": 4,
                  "name": "Coastal Flood",
                  "openFlag": true
                },
                {
                  "id": 5,
                  "name": "Dust Storm",
                  "openFlag": true
                },
                {
                  "id": 6,
                  "name": "Earthquake",
                  "openFlag": true
                },
                {
                  "id": 7,
                  "name": "Evacuation - Immediate",
                  "openFlag": true
                },
                {
                  "id": 8,
                  "name": "Excessive Heat",
                  "openFlag": true
                },
                {
                  "id": 9,
                  "name": "Extreme Cold",
                  "openFlag": true
                },
                {
                  "id": 10,
                  "name": "Extreme Wind",
                  "openFlag": true
                },
                {
                  "id": 11,
                  "name": "Flash Flood",
                  "openFlag": true
                },
                {
                  "id": 12,
                  "name": "Flood",
                  "openFlag": true
                },
                {
                  "id": 13,
                  "name": "Gale",
                  "openFlag": true
                },
                {
                  "id": 14,
                  "name": "High Wind",
                  "openFlag": true
                },
                {
                  "id": 15,
                  "name": "Hurricane Force Wind",
                  "openFlag": true
                },
                {
                  "id": 16,
                  "name": "Hurricane",
                  "openFlag": true
                },
                {
                  "id": 17,
                  "name": "Ice Storm",
                  "openFlag": true
                },
                {
                  "id": 18,
                  "name": "Lake Effect Snow",
                  "openFlag": true
                },
                {
                  "id": 19,
                  "name": "Lakeshore Flood",
                  "openFlag": true
                },
                {
                  "id": 20,
                  "name": "Red Flag",
                  "openFlag": true
                },
                {
                  "id": 21,
                  "name": "Severe Thunderstorm",
                  "openFlag": true
                },
                {
                  "id": 22,
                  "name": "Snow Squall",
                  "openFlag": true
                },
                {
                  "id": 23,
                  "name": "Storm Surge",
                  "openFlag": true
                },
                {
                  "id": 24,
                  "name": "Storm",
                  "openFlag": true
                },
                {
                  "id": 25,
                  "name": "Tornado",
                  "openFlag": true
                },
                {
                  "id": 26,
                  "name": "Tropical Storm",
                  "openFlag": true
                },
                {
                  "id": 27,
                  "name": "Tsunami",
                  "openFlag": true
                },
                {
                  "id": 28,
                  "name": "Typhoon",
                  "openFlag": true
                },
                {
                  "id": 29,
                  "name": "Volcano",
                  "openFlag": true
                },
                {
                  "id": 30,
                  "name": "Wind Chill",
                  "openFlag": true
                },
                {
                  "id": 31,
                  "name": "Winter Storm",
                  "openFlag": true
                }
              ],
              "showEventTypeFlag": true,
              "tipsMap": {
                "stormAdvanceBackupTimeIntro": "Customize how long before a NWS weather event the aPower(s) should switch to backup mode. Auto-activate, the default, is recommended.",
                "stormNoticeEnableIntro": "Automatically activate backup power when an adverse weather events approaches, or decide each time whether to activate backup power when you receive an NWS alert.",
                "stormAutoActivateIntro": "Backup mode charging of the aPowers will be automatically initiated based on storm timing in the NWS event message.",
                "beforeStormBackupSettingTitle": "Before each NWS event.",
                "stormHedgeIntro": "With Storm Hedge enabled. the aGate will receive National Weather Service (NWS) warnings about approaching adverse weather events. The aGate will then prioritize charging the aPower(s) to 100%. If there is an outage. aPower will power household loads.",
                "stormAskEachTimeIntro": "The system sends an alert for each NWS notification. The default is auto-activate backup.",
                "closeStormHedgeTip": "With Storm Hedge disabled, the aGate will not receive National Weather Service (NWS) warnings about adverse weather events near your household."
              },
              "advanceNoticeTime": null
            }        
            """
        )
    )
