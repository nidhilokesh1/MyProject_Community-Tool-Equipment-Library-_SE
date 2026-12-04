"""Fuzz testing and regression suite for thermostat_control.py (Lab 7)."""

from hypothesis import given, settings, strategies as st
from thermostat_control import average_temperature, parse_setpoint, schedule_slot


@settings(max_examples=300)
@given(st.text() | st.none())
def test_parse_setpoint_no_crash(sample):
    result = parse_setpoint(sample)
    assert result is None or isinstance(result, float)


@settings(max_examples=300)
@given(st.text() | st.none())
def test_average_temperature_no_crash(sample):
    result = average_temperature(sample)
    assert result is None or isinstance(result, float)


@settings(max_examples=300)
@given(st.text() | st.none())
def test_schedule_slot_no_crash(sample):
    result = schedule_slot(sample)
    assert result is None or isinstance(result, str)


def test_parse_setpoint_valid_and_edge_cases():
    assert parse_setpoint("21.5C") == 21.5
    assert parse_setpoint("68F") == 20.0
    assert parse_setpoint("nanC") is None
    assert parse_setpoint("infF") is None
    assert parse_setpoint("1e309C") is None
    assert parse_setpoint("") is None
    assert parse_setpoint(None) is None


def test_average_temperature_valid_and_edge_cases():
    assert average_temperature("20.0, 22.0, 24.0") == 22.0
    assert average_temperature("") is None
    assert average_temperature("20,,22") is None
    assert average_temperature("nan,20") is None
    assert average_temperature("1e308,1e308") is None


def test_schedule_slot_valid_and_edge_cases():
    assert schedule_slot("04:05") == "night 05"
    assert schedule_slot("07:30") == "day 30"
    assert schedule_slot("24:00") is None
    assert schedule_slot("12:60") is None
    assert schedule_slot("12:30:45") is None
    assert schedule_slot("bad") is None
