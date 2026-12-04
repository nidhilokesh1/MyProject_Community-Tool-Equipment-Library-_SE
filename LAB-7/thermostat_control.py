"""Smart Thermostat Controller hardened against fuzz testing inputs (Lab 7)."""

import math
import re


def parse_setpoint(text):
    """Parse a temperature setpoint string like '21.5C' or '70F' into Celsius."""
    try:
        if not isinstance(text, str):
            return None
        cleaned = text.strip()
        if len(cleaned) < 2:
            return None

        unit = cleaned[-1].upper()
        if unit not in ("C", "F"):
            return None

        raw_num = cleaned[:-1].strip()
        if not raw_num or "_" in raw_num:
            return None

        value = float(raw_num)
        if not math.isfinite(value):
            return None

        if unit == "F":
            value = (value - 32.0) * 5.0 / 9.0

        if not math.isfinite(value):
            return None
        return round(value, 1)
    except (ValueError, TypeError, OverflowError):
        return None


def average_temperature(readings_csv):
    """Compute the mean temperature from a comma-separated list of finite readings."""
    try:
        if not isinstance(readings_csv, str):
            return None
        parts = readings_csv.split(",")
        if not parts or any(not part.strip() or "_" in part for part in parts):
            return None

        values = [float(part.strip()) for part in parts]
        if not all(math.isfinite(v) for v in values):
            return None

        avg = sum(values) / len(values)
        return avg if math.isfinite(avg) else None
    except (ValueError, TypeError, OverflowError):
        return None


def schedule_slot(time_text):
    """Classify an ASCII HH:MM 24-hour timestamp into 'night MM' or 'day M'."""
    try:
        if not isinstance(time_text, str):
            return None
        cleaned = time_text.strip()
        match = re.fullmatch(r"([0-9]{2}):([0-9]{2})", cleaned)
        if not match:
            return None

        hour = int(match.group(1))
        minute = int(match.group(2))
        if hour > 23 or minute > 59:
            return None

        if hour < 6:
            return f"night {minute:02d}"
        return f"day {minute}"
    except (ValueError, TypeError, OverflowError):
        return None


def main():
    """Interactive CLI demonstration for Lab 7."""
    print("==== Running parse_setpoint ====")
    user_input = input("Enter a setpoint (e.g. 21.5C or 70F): ")
    print("Setpoint in Celsius:", parse_setpoint(user_input))

    print("\n==== Running average_temperature ====")
    user_input = input("Enter sensor readings as CSV (e.g. 20.5,21,22.5): ")
    print("Average Temperature:", average_temperature(user_input))

    print("\n==== Running schedule_slot ====")
    user_input = input("Enter a time as HH:MM (e.g. 07:30): ")
    print("Schedule Slot:", schedule_slot(user_input))


if __name__ == "__main__":
    main()
