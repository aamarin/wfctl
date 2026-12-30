"""The scenarios, one file for each."""
from __future__ import annotations

from live_scenarios._model import Scenario
from live_scenarios.scenarios import s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12

SCENARIOS: tuple[Scenario, ...] = tuple(
    module.SCENARIO for module in (s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12)
)
