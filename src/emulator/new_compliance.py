from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel, Field

from emulator import Response

# cSpell:words OLRT, DBUF, DBOF, Vref

router = APIRouter(prefix="/newCompliance")


def Not(v: Any) -> bool:
    return not v

class Condition(BaseModel):
    and_: list[str] = Field(alias="and", default=[], exclude_if=Not)
    or_: list[str] = Field(alias="or", default=[], exclude_if=Not)


class Value(BaseModel):
    value: str
    label: str


class Content(BaseModel):
    name: str
    key: str
    type: int
    valueType: str
    defaultValue: str
    minValue: str
    maxValue: str
    accuracy: int | None = None
    rateUnit: str | None = None
    unit: str
    value: str | int | None = None
    description: str
    rank: int
    needSend: int
    values: list[Value] | None = None
    hide: int
    enableCondition: Condition | None = None
    validCondition: Condition | None = None
    sendRule: str | None = None
    showUnit: int


class Parameters(BaseModel):
    sectionTitle: str | None = None
    rank: int
    content: list[Content]


class Catalog(BaseModel):
    headLine: str
    rank: int
    parameters: list[Parameters]


class ComplianceDetailResult(BaseModel):
    complianceRuleType: str | None = None
    complianceRuleTypeName: str | None = None
    countryId: int
    country: str
    provinceId: str | None = None
    province: str
    systemId: int
    fromTemplateId: int
    templateFromType: int
    catalog: list[Catalog]
    alertMessage: str | None = None


ComplianceDetailResponse = Response[ComplianceDetailResult]


@router.get("/getComplianceDetailById")
async def getComplianceDetailById(systemId: int) -> ComplianceDetailResponse:
    return ComplianceDetailResponse(
        result=ComplianceDetailResult.model_validate_json(
            """
            {
              "complianceRuleType": null,
              "complianceRuleTypeName": null,
              "countryId": 2,
              "country": "United States",
              "provinceId": null,
              "province": "North Carolina",
              "systemId": 0,
              "fromTemplateId": 2,
              "templateFromType": 2,
              "catalog": [
                {
                  "headLine": "Frequency-Droop",
                  "rank": 151,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 151,
                      "content": [
                        {
                          "name": "PF_OLRT",
                          "key": "PF_OLRT_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "5.0",
                          "minValue": "0.0",
                          "maxValue": "90.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "5.0",
                          "description": "",
                          "rank": 151,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PF_KUF",
                          "key": "PF_KUF_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.05",
                          "minValue": "0.02",
                          "maxValue": "0.07",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "",
                          "value": "0.05",
                          "description": "",
                          "rank": 150,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PF_KOF",
                          "key": "PF_KOF_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.05",
                          "minValue": "0.02",
                          "maxValue": "0.07",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "",
                          "value": "0.05",
                          "description": "",
                          "rank": 149,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PF_DBUF",
                          "key": "PF_DBUF_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.036",
                          "minValue": "0.017",
                          "maxValue": "1.0",
                          "accuracy": 3,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "0.036",
                          "description": "",
                          "rank": 148,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PF_DBOF",
                          "key": "PF_DBOF_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.036",
                          "minValue": "0.017",
                          "maxValue": "1.0",
                          "accuracy": 3,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "0.036",
                          "description": "",
                          "rank": 147,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "Frequency-Droop",
                          "key": "PF_MODE_ENABLE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "",
                          "rank": 146,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Permit Service",
                  "rank": 81,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 77,
                      "content": [
                        {
                          "name": "Permit Service",
                          "key": "ES_PERMIT_SERVICE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "",
                          "rank": 77,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    },
                    {
                      "sectionTitle": "Service Voltage",
                      "rank": 79,
                      "content": [
                        {
                          "name": "ES_V_HIGH",
                          "key": "ES_V_HIGH_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "105.0",
                          "minValue": "100.0",
                          "maxValue": "135.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "105.0",
                          "description": "",
                          "rank": 79,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$ES_PERMIT_SERVICE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "ES_V_LOW",
                          "key": "ES_V_LOW_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "91.7",
                          "minValue": "0.0",
                          "maxValue": "100.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "91.7",
                          "description": "",
                          "rank": 78,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$ES_PERMIT_SERVICE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    },
                    {
                      "sectionTitle": "Service Frequency",
                      "rank": 81,
                      "content": [
                        {
                          "name": "ES_F_HIGH",
                          "key": "ES_F_HIGH_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "60.1",
                          "minValue": "45.00",
                          "maxValue": "66.00",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "60.1",
                          "description": "",
                          "rank": 81,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$ES_PERMIT_SERVICE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "ES_F_LOW",
                          "key": "ES_F_LOW_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "59.5",
                          "minValue": "45.00",
                          "maxValue": "66.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "59.5",
                          "description": "",
                          "rank": 80,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$ES_PERMIT_SERVICE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Uninterruptible Backup",
                  "rank": 152,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 152,
                      "content": [
                        {
                          "name": "Uninterruptible Backup",
                          "key": "gridFastEnable",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "0",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 0,
                          "description": "web\uff1a\u5feb\u68c0\u529f\u80fd\u53ea\u5728\u81ea\u5b9a\u4e49\u4e2d\u53ef\u4ee5\u8bbe\u7f6e\uff0c\u6a21\u677f\u4e2d\u754c\u9762\u9690\u85cf\uff0c\u5e76\u9ed8\u8ba4\u4e0b\u53d1\u4e3a\u7981\u6b62\u4f7f\u80fd\\nAPP\uff1a\u7edf\u4e00\u9690\u85cf",
                          "rank": 152,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 1,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Normal Ramp",
                  "rank": 82,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 82,
                      "content": [
                        {
                          "name": "NORMAL_RAMP",
                          "key": "NORMAL_RAMP_AS",
                          "type": 1,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "0",
                          "maxValue": "1000",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "s",
                          "value": 1,
                          "description": "V8.8\u4ee5\u4e0b\uff1a\u6ca1\u6709\uff1bV8.8\u53ca\u4ee5\u4e0a\uff1a\u9ed8\u8ba41\uff080~1000\uff09",
                          "rank": 82,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Soft-Start Ramp ",
                  "rank": 84,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 84,
                      "content": [
                        {
                          "name": "ES_RAMP_RATE",
                          "key": "ES_RAMP_RATE_AS",
                          "type": 1,
                          "valueType": "int",
                          "defaultValue": "50",
                          "minValue": "1",
                          "maxValue": "1000",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "s",
                          "value": 50,
                          "description": "V8.8\u4ee5\u4e0b\uff1a\u9ed8\u8ba4300\uff081~1000\uff09\uff1bV8.8\u53ca\u4ee5\u4e0a\uff1a\u9ed8\u8ba450\uff080~1000\uff09",
                          "rank": 84,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "ES_DELAY",
                          "key": "ES_DELAY_AS",
                          "type": 1,
                          "valueType": "int",
                          "defaultValue": "300",
                          "minValue": "0",
                          "maxValue": "600",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "s",
                          "value": 300,
                          "description": "",
                          "rank": 83,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Unintentional Islanding Mode",
                  "rank": 85,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 85,
                      "content": [
                        {
                          "name": "Unintentional Islanding Mode",
                          "key": "UI_MODE_ENABLE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 0,
                          "description": "",
                          "rank": 85,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Trip and Ride Through",
                  "rank": 103,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 103,
                      "content": [
                        {
                          "name": "UF2_TRIP_T",
                          "key": "UF2_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.16",
                          "minValue": "0.0",
                          "maxValue": "1000.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "0.16",
                          "description": "",
                          "rank": 103,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UF2_TRIP_F",
                          "key": "UF2_TRIP_F_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "56.5",
                          "minValue": "45.0",
                          "maxValue": "60.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "56.5",
                          "description": "UF1_F>=UF2_F",
                          "rank": 102,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UF1_TRIP_T",
                          "key": "UF1_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "300.0",
                          "minValue": "0.0",
                          "maxValue": "1000.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "300.0",
                          "description": "",
                          "rank": 101,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UF1_TRIP_F",
                          "key": "UF1_TRIP_F_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "58.5",
                          "minValue": "45",
                          "maxValue": "60",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "58.5",
                          "description": "UF1_F>=UF2_F",
                          "rank": 100,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": {
                            "and": [
                              "$UF2_TRIP_F_AS:$4:$UF1_TRIP_F_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OF2_TRIP_T",
                          "key": "OF2_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.16",
                          "minValue": "0.0",
                          "maxValue": "1000.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "0.16",
                          "description": "",
                          "rank": 99,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OF2_TRIP_F",
                          "key": "OF2_TRIP_F_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "62.0",
                          "minValue": "45.0",
                          "maxValue": "66.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "62.0",
                          "description": "OF1_F<=OF2_F",
                          "rank": 98,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OF1_TRIP_T",
                          "key": "OF1_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "300.0",
                          "minValue": "0.0",
                          "maxValue": "1000.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "300.0",
                          "description": "",
                          "rank": 97,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OF1_TRIP_F",
                          "key": "OF1_TRIP_F_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "61.2",
                          "minValue": "45.0",
                          "maxValue": "66.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "Hz",
                          "value": "61.2",
                          "description": "OF1_F<=OF2_F",
                          "rank": 96,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": {
                            "and": [
                              "$OF1_TRIP_F_AS:$4:$OF2_TRIP_F_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UV3_TRIP_T",
                          "key": "UV3_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "2.0",
                          "minValue": "0.0",
                          "maxValue": "21.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "2.0",
                          "description": "",
                          "rank": 95,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UV3_TRIP_V",
                          "key": "UV3_TRIP_V_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "50.0",
                          "minValue": "0.0",
                          "maxValue": "50.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "50.0",
                          "description": "UV1_V>=UV2_V>=UV3_V",
                          "rank": 94,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UV2_TRIP_T",
                          "key": "UV2_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "2.0",
                          "minValue": "0.0",
                          "maxValue": "21.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "2.0",
                          "description": "",
                          "rank": 93,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UV2_TRIP_V",
                          "key": "UV2_TRIP_V_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "50.0",
                          "minValue": "0.0",
                          "maxValue": "50.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "50.0",
                          "description": "UV1_V>=UV2_V>=UV3_V",
                          "rank": 92,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": {
                            "and": [
                              "$UV2_TRIP_V_AS:$5:$UV3_TRIP_V_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UV1_TRIP_T",
                          "key": "UV1_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "21.0",
                          "minValue": "0.0",
                          "maxValue": "50.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "21.0",
                          "description": "",
                          "rank": 91,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "UV1_TRIP_V",
                          "key": "UV1_TRIP_V_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "88.0",
                          "minValue": "0.0",
                          "maxValue": "88.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "80",
                          "description": "UV1_V>=UV2_V>=UV3_V",
                          "rank": 90,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": {
                            "and": [
                              "$UV1_TRIP_V_AS:$5:$UV2_TRIP_V_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OV2_TRIP_T",
                          "key": "OV2_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.16",
                          "minValue": "0.0",
                          "maxValue": "11.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "0.16",
                          "description": "",
                          "rank": 89,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OV2_TRIP_V",
                          "key": "OV2_TRIP_V_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "120.0",
                          "minValue": "120.0",
                          "maxValue": "125.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "125",
                          "description": "OV1_V<=OV2_V",
                          "rank": 88,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OV1_TRIP_T",
                          "key": "OV1_TRIP_T_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "13.0",
                          "minValue": "0.0",
                          "maxValue": "21.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "13.0",
                          "description": "",
                          "rank": 87,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "OV1_TRIP_V",
                          "key": "OV1_TRIP_V_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "110.0",
                          "minValue": "110.0",
                          "maxValue": "120.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "120",
                          "description": "OV1_V<=OV2_V",
                          "rank": 86,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": {
                            "and": [
                              "$OV1_TRIP_V_AS:$4:$OV2_TRIP_V_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Constant Power Factor",
                  "rank": 107,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 107,
                      "content": [
                        {
                          "name": "CONST_PF_EXCITATION",
                          "key": "CONST_PF_EXCITATION",
                          "type": 4,
                          "valueType": "string",
                          "defaultValue": "INJ",
                          "minValue": "ABS",
                          "maxValue": "INJ",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "ABS/INJ",
                          "value": "INJ",
                          "description": "ABS\u4e3a\u201c-\u201d/INJ\u4e3a\u201c+\u201d",
                          "rank": 107,
                          "needSend": 0,
                          "values": [
                            {
                              "value": "ABS",
                              "label": "ABS"
                            },
                            {
                              "value": "INJ",
                              "label": "INJ"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$CONST_PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 0
                        },
                        {
                          "name": "CONST_PF_OLRT",
                          "key": "CONST_PF_OLRT_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "10.0",
                          "minValue": "0.0",
                          "maxValue": "90.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "10.0",
                          "description": "",
                          "rank": 106,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$CONST_PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "CONST_PF",
                          "key": "CONST_PF_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "1.0",
                          "minValue": "0.85",
                          "maxValue": "1",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "\u4f20\u8f93\u65f6\u6309\u6b63\u8d1f\u4f20\u8f93\uff0c\u9875\u9762\u6309ABS/INJ\u663e\u793a",
                          "rank": 105,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$CONST_PF_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": "[\\"$CONST_PF_AS:$7:$CONST_PF_EXCITATION\\"]",
                          "showUnit": 1
                        },
                        {
                          "name": "Constant Power Factor",
                          "key": "CONST_PF_MODE_ENABLE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "",
                          "rank": 104,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Constant Reactive Power",
                  "rank": 111,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 111,
                      "content": [
                        {
                          "name": "CONST_Q_EXCITATION",
                          "key": "CONST_Q_EXCITATION",
                          "type": 4,
                          "valueType": "string",
                          "defaultValue": "INJ",
                          "minValue": "ABS",
                          "maxValue": "INJ",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "ABS/INJ",
                          "value": "INJ",
                          "description": "ABS\u4e3a\u201c-\u201d/INJ\u4e3a\u201c+\u201d",
                          "rank": 111,
                          "needSend": 0,
                          "values": [
                            {
                              "value": "ABS",
                              "label": "ABS"
                            },
                            {
                              "value": "INJ",
                              "label": "INJ"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$CONST_Q_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 0
                        },
                        {
                          "name": "CONST_Q_OLRT",
                          "key": "CONST_Q_OLRT_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "10.0",
                          "minValue": "0.0",
                          "maxValue": "90.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "10.0",
                          "description": "",
                          "rank": 110,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$CONST_Q_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "CONST_Q",
                          "key": "CONST_Q_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "44.0",
                          "minValue": "0",
                          "maxValue": "53",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": 44,
                          "description": "\u4f20\u8f93\u65f6\u6309\u6b63\u8d1f\u4f20\u8f93\uff0c\u9875\u9762\u6309ABS/INJ\u663e\u793a",
                          "rank": 109,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$CONST_Q_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": "[\\"$CONST_Q_AS:$7:$CONST_Q_EXCITATION\\"]",
                          "showUnit": 1
                        },
                        {
                          "name": "Constant Reactive Power",
                          "key": "CONST_Q_MODE_ENABLE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "",
                          "rank": 108,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Voltage-Active Power",
                  "rank": 118,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 118,
                      "content": [
                        {
                          "name": "PV_OLRT",
                          "key": "PV_OLRT_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "10.0",
                          "minValue": "0.0",
                          "maxValue": "90.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "10.0",
                          "description": "",
                          "rank": 118,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PV_CURVE_P'2(load)",
                          "key": "PV_CURVE_P2_LOAD_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.0",
                          "minValue": "-100.0",
                          "maxValue": "0.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "0.0",
                          "description": "PV_CURVE_P2(gen)\u548cPV_CURVE_P'2(load)\u53ea\u8981\u6709\u4e00\u4e2a\u503c\u4e3a\u975e\u96f6\uff0c\u53e6\u4e00\u4e2a\u81ea\u52a8\u7f6e\u4e3a0 ",
                          "rank": 117,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "or": [
                              "$PV_CURVE_P2_GEN_AS:$0:0",
                              "$PV_CURVE_P2_LOAD_AS:$0:0"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PV_CURVE_P2(gen)",
                          "key": "PV_CURVE_P2_GEN_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "20.0",
                          "minValue": "0.0",
                          "maxValue": "100.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "20.0",
                          "description": "P1>=P2",
                          "rank": 116,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "or": [
                              "$PV_CURVE_P2_GEN_AS:$0:0",
                              "$PV_CURVE_P2_LOAD_AS:$0:0"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PV_CURVE_V2",
                          "key": "PV_CURVE_V2_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "110.0",
                          "minValue": "106.0",
                          "maxValue": "110.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "110.0",
                          "description": "V1<=V2",
                          "rank": 115,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PV_CURVE_P1",
                          "key": "PV_CURVE_P1_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "100.0",
                          "minValue": "0.0",
                          "maxValue": "100.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "100.0",
                          "description": "P1>=P2",
                          "rank": 114,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$PV_CURVE_P1_AS:$5:$PV_CURVE_P2_GEN_AS",
                              "$PV_CURVE_P1_AS:$5:$PV_CURVE_P2_LOAD_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "PV_CURVE_V1",
                          "key": "PV_CURVE_V1_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "106.0",
                          "minValue": "105.0",
                          "maxValue": "109.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "106.0",
                          "description": "V1<=V2",
                          "rank": 113,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$PV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$PV_CURVE_V1_AS:$4:$PV_CURVE_V2_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "Voltage-Active Power",
                          "key": "PV_MODE_ENABLE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "1.0",
                          "rank": 112,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Active Power-Reactive Power",
                  "rank": 132,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 132,
                      "content": [
                        {
                          "name": "QP_OLRT",
                          "key": "QP_OLRT_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "10.0",
                          "minValue": "0.0",
                          "maxValue": "90.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "10.0",
                          "description": "",
                          "rank": 132,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_Q'3(load)",
                          "key": "QP_CURVE_Q3_LOAD_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "44.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "44.0",
                          "description": "Q'3(load)>=Q'2(load)>=Q'1(load)",
                          "rank": 131,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_Q3_LOAD_AS:$5:$QP_CURVE_Q2_LOAD_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_Q'2(load)",
                          "key": "QP_CURVE_Q2_LOAD_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "0.0",
                          "description": "Q'3(load)>=Q'2(load)>=Q'1(load)",
                          "rank": 130,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_Q2_LOAD_AS:$5:$QP_CURVE_Q1_LOAD_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_Q'1(load)",
                          "key": "QP_CURVE_Q1_LOAD_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "0.0",
                          "description": "Q'3(load)>=Q'2(load)>=Q'1(load)",
                          "rank": 129,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_Q1(gen)",
                          "key": "QP_CURVE_Q1_GEN_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "0.0",
                          "description": "Q1(gen)>=Q2(gen)>=Q3(gen)",
                          "rank": 128,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_Q1_GEN_AS:$5:$QP_CURVE_Q2_GEN_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_Q2(gen)",
                          "key": "QP_CURVE_Q2_GEN_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "0.0",
                          "description": "Q1(gen)>=Q2(gen)>=Q3(gen)",
                          "rank": 127,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_Q2_GEN_AS:$5:$QP_CURVE_Q3_GEN_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_Q3(gen)",
                          "key": "QP_CURVE_Q3_GEN_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "-44.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "-44.0",
                          "description": "Q1(gen)>=Q2(gen)>=Q3(gen)",
                          "rank": 126,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_P'3(load)",
                          "key": "QP_CURVE_P3_LOAD_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "-100.0",
                          "minValue": "-100.0",
                          "maxValue": "-50.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "-100.0",
                          "description": "P1(load)>=P2(load)>=P3(load)",
                          "rank": 125,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_P'2(load)",
                          "key": "QP_CURVE_P2_LOAD_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "-50.0",
                          "minValue": "-80.0",
                          "maxValue": "-40.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "-50.0",
                          "description": "P1(load)>=P2(load)>=P3(load)",
                          "rank": 124,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_P2_LOAD_AS:$5:$QP_CURVE_P3_LOAD_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_P'1(load)",
                          "key": "QP_CURVE_P1_LOAD_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "-20.0",
                          "minValue": "-70.0",
                          "maxValue": "0.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "-20.0",
                          "description": "P1(load)>=P2(load)>=P3(load)",
                          "rank": 123,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_P1_LOAD_AS:$5:$QP_CURVE_P2_LOAD_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_P1(gen)",
                          "key": "QP_CURVE_P1_GEN_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "20.0",
                          "minValue": "0.0",
                          "maxValue": "70.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "20.0",
                          "description": "P3(gen)>=P2(gen)>=P1(gen)",
                          "rank": 122,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_P2(gen)",
                          "key": "QP_CURVE_P2_GEN_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "50.0",
                          "minValue": "40.0",
                          "maxValue": "80.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "50.0",
                          "description": "P3(gen)>=P2(gen)>=P1(gen)",
                          "rank": 121,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_P2_GEN_AS:$5:$QP_CURVE_P1_GEN_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QP_CURVE_P3(gen)",
                          "key": "QP_CURVE_P3_GEN_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "100.0",
                          "minValue": "50.0",
                          "maxValue": "100.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "100.0",
                          "description": "P3(gen)>=P2(gen)>=P1(gen)",
                          "rank": 120,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QP_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QP_CURVE_P3_GEN_AS:$5:$QP_CURVE_P2_GEN_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "Active Power-Reactive Power",
                          "key": "QP_MODE_ENABLE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "",
                          "rank": 119,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                },
                {
                  "headLine": "Voltage-Reactive Power",
                  "rank": 145,
                  "parameters": [
                    {
                      "sectionTitle": null,
                      "rank": 145,
                      "content": [
                        {
                          "name": "QV_OLRT",
                          "key": "QV_OLRT_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "5.0",
                          "minValue": "0.0",
                          "maxValue": "90.0",
                          "accuracy": 2,
                          "rateUnit": null,
                          "unit": "s",
                          "value": "5.0",
                          "description": "",
                          "rank": 145,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_Q4",
                          "key": "QV_CURVE_Q4_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "-44.0",
                          "minValue": "-53.0",
                          "maxValue": "0.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "-44.0",
                          "description": "",
                          "rank": 144,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_V4",
                          "key": "QV_CURVE_V4_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "108.0",
                          "minValue": "102.0",
                          "maxValue": "118.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%*Vref",
                          "value": "108.0",
                          "description": "V1<=V2<=V3<=V4",
                          "rank": 143,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_Q3",
                          "key": "QV_CURVE_Q3_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "0.0",
                          "description": "",
                          "rank": 142,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_V3",
                          "key": "QV_CURVE_V3_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "102.0",
                          "minValue": "90.0",
                          "maxValue": "110.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%*Vref",
                          "value": "102.0",
                          "description": "V1<=V2<=V3<=V4",
                          "rank": 141,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QV_CURVE_V3_AS:$4:$QV_CURVE_V4_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_Q2",
                          "key": "QV_CURVE_Q2_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "0.0",
                          "minValue": "-53.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "0.0",
                          "description": "",
                          "rank": 140,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_V2",
                          "key": "QV_CURVE_V2_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "98.0",
                          "minValue": "90.0",
                          "maxValue": "110.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%*Vref",
                          "value": "98.0",
                          "description": "V1<=V2<=V3<=V4",
                          "rank": 139,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QV_CURVE_V2_AS:$4:$QV_CURVE_V3_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_Q1",
                          "key": "QV_CURVE_Q1_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "44.0",
                          "minValue": "0.0",
                          "maxValue": "53.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "44.0",
                          "description": "",
                          "rank": 138,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_CURVE_V1",
                          "key": "QV_CURVE_V1_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "92.0",
                          "minValue": "82.0",
                          "maxValue": "98.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%*Vref",
                          "value": "92.0",
                          "description": "V1<=V2<=V3<=V4",
                          "rank": 137,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": {
                            "and": [
                              "$QV_CURVE_V1_AS:$4:$QV_CURVE_V2_AS"
                            ]
                          },
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_Auto Vref Avg Time",
                          "key": "QV_VREF_OLRT_AS",
                          "type": 1,
                          "valueType": "int",
                          "defaultValue": "2000",
                          "minValue": "300",
                          "maxValue": "5000",
                          "accuracy": 0,
                          "rateUnit": null,
                          "unit": "s",
                          "value": 2000,
                          "description": "",
                          "rank": 136,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_Fixed Vref",
                          "key": "QV_VREF_AS",
                          "type": 1,
                          "valueType": "float",
                          "defaultValue": "100.0",
                          "minValue": "95.0",
                          "maxValue": "105.0",
                          "accuracy": 1,
                          "rateUnit": null,
                          "unit": "%",
                          "value": "100.0",
                          "description": "",
                          "rank": 135,
                          "needSend": 1,
                          "values": null,
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "QV_VREF_AUTO_MODE",
                          "key": "QV_VREF_AUTO_MODE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "",
                          "rank": 134,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": {
                            "and": [
                              "$QV_MODE_ENABLE_AS:$0:1"
                            ]
                          },
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        },
                        {
                          "name": "Voltage-Reactive Power",
                          "key": "QV_MODE_ENABLE_AS",
                          "type": 0,
                          "valueType": "int",
                          "defaultValue": "1",
                          "minValue": "",
                          "maxValue": "",
                          "accuracy": null,
                          "rateUnit": null,
                          "unit": "",
                          "value": 1,
                          "description": "",
                          "rank": 133,
                          "needSend": 1,
                          "values": [
                            {
                              "value": "0",
                              "label": "Disable"
                            },
                            {
                              "value": "1",
                              "label": "Enable"
                            }
                          ],
                          "hide": 0,
                          "enableCondition": null,
                          "validCondition": null,
                          "sendRule": null,
                          "showUnit": 1
                        }
                      ]
                    }
                  ]
                }
              ],
              "alertMessage": null
            }
            """
        )
    )


class Name(BaseModel):
    name: str
    id: int


class ComplianceNameResult(BaseModel):
    list_: list[Name] = Field(alias="list")
    currentId: int = 0
    countryId: int = 2


ComplianceNameResponse = Response[ComplianceNameResult]


@router.get("/getComplianceNameList")
async def getComplianceNameList() -> ComplianceNameResponse:
    return ComplianceNameResponse(
        result=ComplianceNameResult(
            list=[
                Name(name="IEEE 1547-2018", id=135),
                Name(name="User Defined", id=0),
            ],
        )
    )
