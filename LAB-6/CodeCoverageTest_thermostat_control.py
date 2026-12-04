"""Code (statement/line) coverage test suite for thermostat_control.py."""

from thermostat_control import energy_alert, hvac_action, target_temperature


def test_target_temperature_away():
    assert target_temperature("away", True, 12) == 16


def test_target_temperature_sleep_night():
    assert target_temperature("sleep", True, 4) == 18


def test_target_temperature_sleep_day():
    assert target_temperature("sleep", True, 10) == 20


def test_target_temperature_unoccupied():
    assert target_temperature("normal", False, 12) == 18


def test_target_temperature_morning_peak():
    assert target_temperature("normal", True, 7) == 22


def test_target_temperature_evening_peak():
    assert target_temperature("normal", True, 19) == 21


def test_target_temperature_default():
    assert target_temperature("normal", True, 12) == 20


def test_hvac_idle():
    assert hvac_action(20.0, 20.5, 10) == "idle"


def test_hvac_heat_boost():
    assert hvac_action(18, 22, 2) == "heat_boost"


def test_hvac_heat():
    assert hvac_action(18, 22, 10) == "heat"


def test_hvac_cool_boost():
    assert hvac_action(25, 20, 35) == "cool_boost"


def test_hvac_cool():
    assert hvac_action(25, 20, 25) == "cool"


def test_energy_alert_ok_empty():
    assert energy_alert([], 10) == "ok"


def test_energy_alert_ok_below():
    assert energy_alert([5, 8], 10) == "ok"


def test_energy_alert_critical():
    assert energy_alert([15, 20], 10) == "critical"


def test_energy_alert_warning():
    assert energy_alert([15, 5], 10) == "warning"
