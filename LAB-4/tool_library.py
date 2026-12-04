"""Community Tool & Equipment Library Management System (Refactored Version).

Implements the core workflows specified in Problem Statement #52:
- FR-001: Category-based security deposits, loan duration enforcement, and late fees
- FR-002: Real-time inventory search by category, keyword, or depot locker availability
- FR-003: Tool reservation and checkout for specific pickup dates and time slots
- FR-004: Return processing with Custodian damage assessment and photo reference
- FR-005: Automatic overdue detection and late fee calculation
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from enum import Enum
import sys
from typing import Dict, List, Optional


class ToolCategory(str, Enum):
    HAND_TOOL = "hand tool"
    POWER_TOOL = "power tool"
    LAWNMOWER = "lawnmower"
    CAMPING_GEAR = "camping gear"


class DamageSeverity(str, Enum):
    NONE = "none"
    MINOR = "minor"
    MODERATE = "moderate"
    SEVERE = "severe"


@dataclass(frozen=True)
class CategoryPolicy:
    daily_deposit: Decimal
    max_loan_days: int
    daily_late_fee: Decimal


CATEGORY_POLICIES: Dict[ToolCategory, CategoryPolicy] = {
    ToolCategory.HAND_TOOL: CategoryPolicy(
        daily_deposit=Decimal("2.00"), max_loan_days=14, daily_late_fee=Decimal("1.50")
    ),
    ToolCategory.POWER_TOOL: CategoryPolicy(
        daily_deposit=Decimal("5.00"), max_loan_days=7, daily_late_fee=Decimal("4.00")
    ),
    ToolCategory.LAWNMOWER: CategoryPolicy(
        daily_deposit=Decimal("10.00"), max_loan_days=7, daily_late_fee=Decimal("8.00")
    ),
    ToolCategory.CAMPING_GEAR: CategoryPolicy(
        daily_deposit=Decimal("4.00"), max_loan_days=10, daily_late_fee=Decimal("3.00")
    ),
}

DAMAGE_PENALTIES: Dict[DamageSeverity, Decimal] = {
    DamageSeverity.NONE: Decimal("0.00"),
    DamageSeverity.MINOR: Decimal("5.00"),
    DamageSeverity.MODERATE: Decimal("15.00"),
    DamageSeverity.SEVERE: Decimal("35.00"),
}


def _money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def parse_category(raw_category: str) -> ToolCategory:
    if not isinstance(raw_category, str) or not raw_category.strip():
        raise ValueError("Tool category must be a non-empty string.")
    normalized = raw_category.strip().lower().replace("_", " ")
    for category in ToolCategory:
        if category.value == normalized:
            return category
    supported = ", ".join(c.value for c in ToolCategory)
    raise ValueError(f"Unsupported tool category {raw_category!r}. Expected one of: {supported}")


def calculate_security_deposit(category: str | ToolCategory, loan_days: int) -> Decimal:
    """Calculate security deposit using Decimal arithmetic and enforce max loan duration."""
    if isinstance(loan_days, bool) or not isinstance(loan_days, int) or loan_days <= 0:
        raise ValueError("loan_days must be a positive integer.")
    resolved = category if isinstance(category, ToolCategory) else parse_category(category)
    policy = CATEGORY_POLICIES[resolved]
    if loan_days > policy.max_loan_days:
        raise ValueError(
            f"Loan duration {loan_days} days exceeds maximum {policy.max_loan_days} days "
            f"for {resolved.value}."
        )
    return _money(policy.daily_deposit * loan_days)


def calculate_late_fee(category: str | ToolCategory, overdue_days: int) -> Decimal:
    """Calculate late return fee for overdue days (returns 0.00 if not overdue)."""
    if isinstance(overdue_days, bool) or not isinstance(overdue_days, int) or overdue_days < 0:
        raise ValueError("overdue_days must be a non-negative integer.")
    if overdue_days == 0:
        return Decimal("0.00")
    resolved = category if isinstance(category, ToolCategory) else parse_category(category)
    policy = CATEGORY_POLICIES[resolved]
    return _money(policy.daily_late_fee * overdue_days)


@dataclass
class ToolItem:
    tool_id: str
    name: str
    category: ToolCategory
    locker_id: str
    available: bool = True
    condition: str = "Good"


@dataclass
class Reservation:
    reservation_id: str
    tool_id: str
    member_id: str
    pickup_date: date
    time_slot: str
    loan_days: int
    deposit_paid: Decimal
    due_date: date
    returned_date: Optional[date] = None
    late_fee: Decimal = Decimal("0.00")
    damage_severity: DamageSeverity = DamageSeverity.NONE
    damage_fee: Decimal = Decimal("0.00")
    damage_notes: str = ""
    photo_ref: str = ""

    @property
    def refund_amount(self) -> Decimal:
        refund = self.deposit_paid - self.late_fee - self.damage_fee
        return _money(max(Decimal("0.00"), refund))


@dataclass
class ToolLibrarySystem:
    inventory: Dict[str, ToolItem] = field(default_factory=dict)
    reservations: Dict[str, Reservation] = field(default_factory=dict)
    _next_res_num: int = 1

    def add_tool(self, tool: ToolItem) -> None:
        if tool.tool_id in self.inventory:
            raise ValueError(f"Duplicate tool_id: {tool.tool_id}")
        self.inventory[tool.tool_id] = tool

    def search_tools(
        self,
        keyword: str = "",
        category: Optional[str | ToolCategory] = None,
        locker_id: str = "",
        available_only: bool = False,
    ) -> List[ToolItem]:
        resolved_cat = (
            None
            if category is None or category == ""
            else (category if isinstance(category, ToolCategory) else parse_category(category))
        )
        kw = keyword.strip().lower()
        locker = locker_id.strip().lower()
        results: List[ToolItem] = []
        for tool in self.inventory.values():
            if available_only and not tool.available:
                continue
            if resolved_cat is not None and tool.category != resolved_cat:
                continue
            if locker and tool.locker_id.lower() != locker:
                continue
            if kw and kw not in tool.name.lower() and kw not in tool.tool_id.lower():
                continue
            results.append(tool)
        return results

    def reserve_tool(
        self,
        tool_id: str,
        member_id: str,
        pickup_date: date,
        time_slot: str,
        loan_days: int,
    ) -> Reservation:
        if tool_id not in self.inventory:
            raise KeyError(f"Tool not found: {tool_id}")
        tool = self.inventory[tool_id]
        if not tool.available:
            raise ValueError(f"Tool {tool_id} ({tool.name}) is currently unavailable.")
        if not member_id.strip():
            raise ValueError("member_id must not be empty.")
        if not time_slot.strip():
            raise ValueError("time_slot must not be empty.")

        deposit = calculate_security_deposit(tool.category, loan_days)
        res_id = f"RES-{self._next_res_num:03d}"
        self._next_res_num += 1
        tool.available = False

        reservation = Reservation(
            reservation_id=res_id,
            tool_id=tool_id,
            member_id=member_id.strip(),
            pickup_date=pickup_date,
            time_slot=time_slot.strip(),
            loan_days=loan_days,
            deposit_paid=deposit,
            due_date=pickup_date + timedelta(days=loan_days),
        )
        self.reservations[res_id] = reservation
        return reservation

    def return_tool(
        self,
        reservation_id: str,
        return_date: date,
        damage_severity: str | DamageSeverity = DamageSeverity.NONE,
        damage_notes: str = "",
        photo_ref: str = "",
    ) -> Reservation:
        if reservation_id not in self.reservations:
            raise KeyError(f"Reservation not found: {reservation_id}")
        res = self.reservations[reservation_id]
        if res.returned_date is not None:
            raise ValueError(f"Reservation {reservation_id} was already returned.")
        if return_date < res.pickup_date:
            raise ValueError("return_date cannot be earlier than pickup_date.")

        severity = (
            damage_severity
            if isinstance(damage_severity, DamageSeverity)
            else DamageSeverity(damage_severity.strip().lower())
        )
        if severity != DamageSeverity.NONE and not photo_ref.strip():
            raise ValueError("Custodian must attach at least one photo_ref when logging damage.")

        tool = self.inventory[res.tool_id]
        overdue_days = max(0, (return_date - res.due_date).days)
        res.returned_date = return_date
        res.late_fee = calculate_late_fee(tool.category, overdue_days)
        res.damage_severity = severity
        res.damage_fee = DAMAGE_PENALTIES[severity]
        res.damage_notes = damage_notes.strip()
        res.photo_ref = photo_ref.strip()

        tool.available = True
        if severity == DamageSeverity.SEVERE:
            tool.condition = "Needs Repair"
            tool.available = False
        elif severity == DamageSeverity.MODERATE:
            tool.condition = "Fair"
        return res


def seed_sample_library() -> ToolLibrarySystem:
    lib = ToolLibrarySystem()
    sample_tools = [
        ToolItem("T-101", "Cordless Hammer Drill", ToolCategory.POWER_TOOL, "LOCKER-A1"),
        ToolItem("T-102", "Socket Wrench Set (40pc)", ToolCategory.HAND_TOOL, "LOCKER-A2"),
        ToolItem("T-103", "Electric Rotary Lawnmower", ToolCategory.LAWNMOWER, "LOCKER-B1"),
        ToolItem("T-104", "4-Person Dome Camping Tent", ToolCategory.CAMPING_GEAR, "LOCKER-C1"),
        ToolItem("T-105", "Orbital Sander", ToolCategory.POWER_TOOL, "LOCKER-A1"),
    ]
    for item in sample_tools:
        lib.add_tool(item)
    return lib


def run_self_tests() -> None:
    """Verify deposit calculation, validation, search, reservation, and return/damage rules."""
    lib = seed_sample_library()

    assert calculate_security_deposit("power tool", 3) == Decimal("15.00")
    assert calculate_security_deposit("HAND_TOOL", 14) == Decimal("28.00")

    for bad_days in (0, -2, True, 8):
        try:
            calculate_security_deposit("power tool", bad_days)  # type: ignore[arg-type]
            raise AssertionError(f"Expected ValueError for loan_days={bad_days!r}")
        except ValueError:
            pass

    matches = lib.search_tools(keyword="drill", available_only=True)
    assert len(matches) == 1 and matches[0].tool_id == "T-101"

    pickup = date(2026, 12, 1)
    res = lib.reserve_tool("T-101", "MEM-298", pickup, "10:00-11:00", loan_days=3)
    assert res.deposit_paid == Decimal("15.00")
    assert res.due_date == date(2026, 12, 4)
    assert not lib.inventory["T-101"].available

    # Double-booking prevention
    try:
        lib.reserve_tool("T-101", "MEM-300", pickup, "11:00-12:00", loan_days=2)
        raise AssertionError("Expected ValueError on double booking")
    except ValueError:
        pass

    # Damage without photo must fail
    try:
        lib.return_tool(res.reservation_id, date(2026, 12, 5), damage_severity="minor")
        raise AssertionError("Expected ValueError when damage photo_ref is missing")
    except ValueError:
        pass

    # Valid overdue + minor damage return (1 day late = $4.00, minor damage = $5.00)
    returned = lib.return_tool(
        res.reservation_id,
        date(2026, 12, 5),
        damage_severity="minor",
        damage_notes="Scuffed chuck",
        photo_ref="photos/t101_scuff.jpg",
    )
    assert returned.late_fee == Decimal("4.00")
    assert returned.damage_fee == Decimal("5.00")
    assert returned.refund_amount == Decimal("6.00")
    assert lib.inventory["T-101"].available
    print("All 7 self-test checks passed!")


def run_interactive_cli() -> None:
    lib = seed_sample_library()
    print("=== Community Tool & Equipment Library (Refactored CLI) ===")
    while True:
        print("\n1. Search Tools  2. Reserve Tool  3. Return & Assess  4. Exit")
        choice = input("Select option: ").strip()
        try:
            if choice == "1":
                kw = input("Keyword (blank for all): ")
                cat = input("Category (hand tool/power tool/lawnmower/camping gear, blank=all): ")
                tools = lib.search_tools(keyword=kw, category=cat or None)
                for t in tools:
                    status = "Available" if t.available else "Checked Out"
                    print(
                        f"  {t.tool_id} | {t.name} | {t.category.value} | "
                        f"{t.locker_id} | {status}"
                    )
            elif choice == "2":
                tid = input("Tool ID: ").strip()
                mid = input("Member ID: ").strip()
                days = int(input("Loan days: ").strip())
                slot = input("Pickup slot (e.g. 10:00-11:00): ").strip()
                res = lib.reserve_tool(tid, mid, date.today(), slot, days)
                print(
                    f"Reserved {res.reservation_id} | Deposit: ${res.deposit_paid} | "
                    f"Due: {res.due_date}"
                )
            elif choice == "3":
                rid = input("Reservation ID: ").strip()
                days_offset = int(input("Days since pickup: ").strip())
                sev = input("Damage severity (none/minor/moderate/severe): ").strip()
                photo = input("Photo path (required if damaged): ").strip() if sev != "none" else ""
                res = lib.reservations[rid]
                ret = lib.return_tool(
                    rid,
                    res.pickup_date + timedelta(days=days_offset),
                    damage_severity=sev,
                    photo_ref=photo,
                )
                print(
                    f"Returned {ret.reservation_id} | Late Fee: ${ret.late_fee} | "
                    f"Damage Fee: ${ret.damage_fee} | Refund: ${ret.refund_amount}"
                )
            elif choice == "4":
                break
            else:
                print("Invalid choice.")
        except Exception as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    if "--test" in sys.argv:
        run_self_tests()
    else:
        run_interactive_cli()
