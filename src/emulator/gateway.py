import random
import re
from datetime import datetime
from typing import Any, Final, override

from pydantic import BaseModel, Field

from .unchecked import _Battery, _Current, _Noise, _PostChecked

MINUTES_PER_HOUR: Final = 60

class APower(BaseModel):
    id: str
    ratedPwr: int = 5000
    rateBatCap: int = 13600
    modelName: str = "aPower X"


class GeneratorStats(BaseModel):
    sn: str = ""
    p_gen: float = 0
    kwh_gen: float = 0
    genStat: int = 0
    kwhGenLoad: float = 0
    genChBat: float = 0


class SmartCircuitsStats(BaseModel):
    sn: str = ""
    name: tuple[str, str, str] = ("Lamp", "Radio", "EV Charger")
    merged: bool = False
    pro_load: tuple[int, int, int] = (0, 0, 0)
    v2lModeEnable: int = 0
    v2lRunState: int = 0


class Noise(_Noise):
    @classmethod
    def create(cls, id: str) -> "Noise":
        # use last three digits of gateway ID for stats basis
        basis = float(id[-3:]) / 100 if re.search(r"\d{3}$", id) is not None else 10.0
        # pre-calculate 2% and 0.2% of the basis for noise generation
        return cls(basis=basis, two_percent=basis * 0.2, zero_two_percent=basis * 0.002)

    def positive2(self) -> float:
        return random.uniform(0.0, self.two_percent)

    def positive02(self) -> float:
        return random.uniform(0.0, self.zero_two_percent)

    def uniform2(self) -> float:
        return random.uniform(-self.two_percent, self.two_percent)

    def uniform02(self) -> float:
        return random.uniform(-self.zero_two_percent, self.zero_two_percent)

    def basis2(self) -> float:
        return self.basis + self.uniform2()

    def basis02(self) -> float:
        return self.basis + self.uniform02()

    def decrease(self, value: float, amount: float) -> float:
        """Decrease value by an amount, but never below zero."""
        return max(0.0, value - amount)

    def decrease2(self, value: float) -> float:
        """Decrease value by a random amount up to 2% of the basis, but never below zero."""
        return self.decrease(value, self.positive2())

    def decrease02(self, value: float) -> float:
        """Decrease value by a random amount up to 0.2% of the basis, but never below zero."""
        return self.decrease(value, self.positive02())

    def noise2(self, value: float) -> float:
        """Increase or decrease value by up to 2% of the basis, but never below zero."""
        return self.decrease(value, self.uniform2())

    def noise02(self, value: float) -> float:
        """Increase or decrease the value by up to 0.2% of the basis, but never below zero."""
        return self.decrease(value, self.uniform02())


class Totals(BaseModel):
    kwh_uti_in: float = 0
    kwh_uti_out: float = 0
    kwh_sun: float = 0
    kwh_gen: float = 0
    kwhV2l: float = 0
    kwh_fhp_di: float = 0
    kwh_fhp_chg: float = 0
    kwh_load: float = 0


class Stats(_Current):
    noise: Noise = None  # pyright: ignore[reportAssignmentType] # fix in create
    totals: Totals = Totals()
    circuits: SmartCircuitsStats = SmartCircuitsStats()
    generator: GeneratorStats = GeneratorStats()

    @classmethod
    def create(cls, id: str, power: float) -> "Stats":
        noise = Noise.create(id=id)
        return cls(
            noise=noise,
            p_uti=noise.positive2(),
            p_sun=noise.positive2(),
            p_fhp=power - 2 * noise.positive2(),
            p_load=noise.basis2(),
        )


class Gateway(_PostChecked):
    id: str
    name: str
    aPower: list[APower] = Field(default_factory=list)
    battery: _Battery = None  # pyright: ignore[reportAssignmentType] # fix in post_init
    stats: Stats = None  # pyright: ignore[reportAssignmentType] # fix in post_init

    @override
    def model_post_init(self, context: Any) -> None:
        self.battery = _Battery(
            capacity=sum(ap.rateBatCap for ap in self.aPower) / 1000.0,
            power=sum(ap.ratedPwr for ap in self.aPower) / 1000.0,
        )
        self.stats = Stats.create(id=self.id, power=self.battery.power)
        super().model_post_init(context)

    def left_over(self) -> float:
        """Return the amount of power left over after subtracting the load from the total power."""
        return (
            self.stats.p_uti
            + self.stats.p_sun
            + self.stats.generator.p_gen
            - self.stats.p_load
        )

    def bump(self, dt: datetime) -> None:
        # before noon some go up, some go down, after noon the opposite.
        # in general, stats go up by 0.2% and down by 2% or vice versa so they eventually reach 0 or max
        if dt.hour < 12:
            self.stats.p_uti -= self.stats.noise.positive2()  # can "supply" grid
            self.stats.p_sun += self.stats.noise.positive02()
        else:
            self.stats.p_uti += self.stats.noise.positive02()
            self.stats.p_sun = self.stats.noise.decrease2(self.stats.p_sun)
        self.stats.p_load = max(0.2, self.stats.noise.noise2(self.stats.p_load))
        self.stats.p_fhp = max(
            -self.battery.power,
            min(self.battery.power, self.stats.p_fhp + self.left_over()),
        )
        # at midnight reset some stats for the new day
        if dt.hour == 0 and dt.minute == 0:
            self.stats.totals = Totals()
            self.stats.p_uti = self.stats.noise.positive2()
            self.stats.p_sun = 0.0
        else:
            if self.stats.p_uti > 0:
                self.stats.totals.kwh_uti_in += self.stats.p_uti / MINUTES_PER_HOUR
            else:
                self.stats.totals.kwh_uti_out += -self.stats.p_uti / MINUTES_PER_HOUR
            self.stats.totals.kwh_sun += self.stats.p_sun / MINUTES_PER_HOUR
            self.stats.totals.kwh_gen += self.stats.generator.p_gen / MINUTES_PER_HOUR
            if self.stats.p_fhp > 0:
                self.stats.totals.kwh_fhp_di += self.stats.p_fhp / MINUTES_PER_HOUR
            else:
                self.stats.totals.kwh_fhp_chg += -self.stats.p_fhp / MINUTES_PER_HOUR
            self.stats.totals.kwh_load += self.stats.p_load / MINUTES_PER_HOUR

    @property
    def has_circuits(self) -> bool:
        return bool(self.stats.circuits.sn)

    @property
    def has_generator(self) -> bool:
        return bool(self.stats.generator.sn)


BadGatewayError = ValueError("bad gateway")
