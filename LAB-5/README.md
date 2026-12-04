# Lab 5: Static Code Analysis — Digital Wallet & Payment Tracker

**Course:** Software Engineering (SE)  
**Starter Repository:** `SETAPESU26/L5_29_digital_wallet`  
**Student:** Nidhi L (`PES1UG24CS298`)

---

## Results Summary

| Analyzer | Initial Score / Findings | Final Score / Findings | Report Files |
| :--- | :--- | :--- | :--- |
| **Pylint** | `5.69/10` | **`10.00/10`** | `pylint_report_before.txt`, `pylint_report_after.txt` |
| **Bandit** | `4` issues (`B324`, `B306`, `B105`, `B311`) | **`0` issues** | `bandit_report_before.txt`, `bandit_report_after.txt` |
| **Flake8** | `4` style errors (`E261`, `E225`, `E231`, `E305`) | **`0` errors** | `flake8_report_before.txt`, `flake8_report_after.txt` |

---

## Deliverables

- `digital_wallet.py` — Cleaned and security-hardened digital wallet module
- `issues.md` — Detailed issue table with severity, lines, descriptions, and fixes
- `findings.md` — Before/after comparison across Pylint, Bandit, and Flake8
- `reflection.md` — Answers to the Lab 5 reflection questions
- `pylint_report_before.txt` / `pylint_report_after.txt`
- `bandit_report_before.txt` / `bandit_report_after.txt`
- `flake8_report_before.txt` / `flake8_report_after.txt`

---

## How to Run & Verify

```powershell
python digital_wallet.py
python -m pylint digital_wallet.py
python -m bandit -r digital_wallet.py
python -m flake8 digital_wallet.py
```
