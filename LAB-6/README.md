# LAB-6: Code and Branch Coverage Analysis — Smart Thermostat Controller

**Course:** Software Engineering (SE)  
**Starter Repository:** `SETAPESU26/L6_L7_29_thermostat_control` (`lab6`)  
**Student:** Nidhi L (`PES1UG24CS298`)

---

## Deliverables Summary

| File | Description | Coverage Achieved |
| :--- | :--- | :--- |
| `thermostat_control.py` | Source module under test (`target_temperature`, `hvac_action`, `energy_alert`) | — |
| `CodeCoverageTest_thermostat_control.py` | Statement/line coverage tests (`16` tests) | **100% Line (`35/35` statements)** |
| `BranchCoverageTest_thermostat_control.py` | Decision & boundary branch coverage tests (`11` tests) | **100% Branch (`28/28` branches, `0` partial)** |
| `test_thermostat_control.py` | Combined test suite (`54` collected tests with `pytest.ini`) | **100% Line & Branch** |
| `pytest.ini` | Pytest discovery pattern for `*Test_*.py` and `test_*.py` | — |
| `code_coverage_screenshot.png` | Captured terminal output for line coverage | **100%** |
| `branch_coverage_screenshot.png` | Captured terminal output for branch coverage | **100%** |

---

## Commands & Observed Results

### 1. Code (Line) Coverage
```powershell
python -m coverage run -m pytest CodeCoverageTest_thermostat_control.py
python -m coverage report -m
```
- **Statements:** `35` | **Missed:** `0` | **Line Coverage:** **`100%`** (`16 passed`)

### 2. Branch Coverage
```powershell
python -m coverage run --branch -m pytest BranchCoverageTest_thermostat_control.py
python -m coverage report -m
```
- **Statements:** `35` | **Branches:** `28` | **Partial Branches (`BrPart`):** `0` | **Branch Coverage:** **`100%`** (`11 passed`)

### 3. Full Suite
```powershell
python -m pytest -v
```
- **`54 passed`**
