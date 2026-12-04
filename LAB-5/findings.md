# Lab 5: Static Code Analysis Findings

## Before vs After Summary

| Tool | Before Refactoring | After Refactoring |
| :--- | :--- | :--- |
| **Pylint** | `5.69/10` (25 messages: `C0114`, `C0116`, `C0103`, `W0102`, `W0603`, `W0613`) | **`10.00/10`** (`0` messages) |
| **Bandit** | `4` issues (`1` High `B324`, `1` Medium `B306`, `2` Low `B105`, `B311`) | **`0` issues identified** |
| **Flake8** | `4` style errors (`E261`, `E225`, `E231`, `E305`) | **`0` errors** |

## Report Files
- `pylint_report_before.txt` / `pylint_report_after.txt`
- `bandit_report_before.txt` / `bandit_report_after.txt`
- `flake8_report_before.txt` / `flake8_report_after.txt`
