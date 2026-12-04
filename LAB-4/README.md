# LAB-4: AI-Assisted Debugging & Refactoring — Community Tool & Equipment Library

**Course:** Software Engineering (SE) — Problem Statement #52  
**Project:** Community Tool & Equipment Library  
**Student:** Nidhi L (`PES1UG24CS298`)

---

## Folder Contents

| File | Description |
| :--- | :--- |
| `tool_library.py` | Refactored Python implementation of the Community Tool & Equipment Library core workflows (`FR-001` to `FR-005`), including automated self-tests (`--test`) and interactive CLI mode |
| `before.mp4` | Walkthrough demonstrating the initial prototype bugs (float drift, negative/boolean `loan_days`, case-sensitive `KeyError`, double-booking, missing late-fee & damage-photo checks) |
| `after.mp4` | Walkthrough demonstrating the AI-refactored `tool_library.py` enforcing all validation, reservation, overdue fee, and damage-assessment rules with all 7 self-tests passing |
| `chat_history.pdf` | Exported AI-assisted debugging, refactoring, and verification transcript |
| `README.md` | Documentation of the problem, bugs fixed, refactoring summary, and execution steps |

---

## Summary of Bugs Fixed & Refactoring Improvements

| Area | Before (Initial Prototype) | After (AI-Assisted Refactoring) |
| :--- | :--- | :--- |
| **Deposit Arithmetic (`FR-001`)** | Used binary `float` arithmetic (`2.0`, `5.0`, `10.0`), risking rounding drift | Uses `Decimal` with `ROUND_HALF_UP` to 2 decimal places |
| **Input & Limit Validation (`FR-001`)** | Accepted `0`, negative days, `True`/`False`, and unlimited durations; `KeyError` on `'Power Tool'` | Rejects `bool`, `<= 0`, and durations above category limits (`7`–`14` days); normalizes categories via `ToolCategory` Enum |
| **Inventory Search (`FR-002`)** | No filtering by depot locker or availability status | `search_tools()` supports keyword, category, `locker_id`, and `available_only` filters |
| **Reservation Guard (`FR-003`)** | Allowed two members to reserve the same `tool_id` simultaneously | Checks `tool.available` atomically and raises `ValueError` on double-booking |
| **Returns, Late Fees & Damage (`FR-004`, `FR-005`)** | Overdue days ignored; damage logged without photo proof | Computes category-based daily late fees automatically, enforces `photo_ref` when damage != `none`, and holds `severe` items as `Needs Repair` |

---

## How to Run

```bash
# Run automated verification checks (7 assertions covering FR-001 to FR-005)
python tool_library.py --test

# Launch interactive CLI
python tool_library.py
```
