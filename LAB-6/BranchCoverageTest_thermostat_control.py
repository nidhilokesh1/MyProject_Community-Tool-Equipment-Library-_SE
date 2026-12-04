"""Branch coverage test suite for thermostat_control.py."""

from thermostat_control import energy_alert, hvac_action, target_temperature


def test_away_branch():
    assert target_temperature("away", True, 12) == 16


def test_sleep_early_and_late_boundaries():
    assert target_temperature("sleep", True, 0) == 18
    assert target_temperature("sleep", True, 5) == 18
    assert target_temperature("sleep", True, 22) == 18
    assert target_temperature("sleep", True, 23) == 18


def test_sleep_daytime_boundaries():
    assert target_temperature("sleep", True, 6) == 20
    assert target_temperature("sleep", False, 12) == 20
    assert target_temperature("sleep", True, 21) == 20


def test_unoccupied_branch():
    assert target_temperature("normal", False, 8) == 18


def test_morning_peak_boundaries():
    assert target_temperature("normal", True, 6) == 22
    assert target_temperature("normal", True, 8) == 22


def test_evening_peak_boundaries():
    assert target_temperature("normal", True, 17) == 21
    assert target_temperature("normal", True, 21) == 21


def test_normal_default_branches():
    assert target_temperature("normal", True, 5) == 20
    assert target_temperature("normal", True, 9) == 20
    assert target_temperature("normal", True, 22) == 20


def test_hvac_idle_branches():
    assert hvac_action(20.0, 20.0, 15) == "idle"
    assert hvac_action(20.0, 20.99, 10) == "idle"
    assert hvac_action(20.99, 20.0, 10) == "idle"


def test_hvac_heat_branches():
    assert hvac_action(18, 22, 4) == "heat_boost"
    assert hvac_action(18, 22, 5) == "heat"
    assert hvac_action(20.0, 21.0, 10) == "heat"


def test_hvac_cool_branches():
    assert hvac_action(25, 20, 31) == "cool_boost"
    assert hvac_action(25, 20, 30) == "cool"
    assert hvac_action(21.0, 20.0, 25) == "cool"


def test_energy_alert_branches():
    assert energy_alert([], 10) == "ok"
    assert energy_alert([10, 9], 10) == "ok"
    assert energy_alert([15, 20, 5], 10) == "critical"
    assert energy_alert([15, 5], 10) == "warning"
    assert energy_alert([15, 5, 5], 10) == "warning"
