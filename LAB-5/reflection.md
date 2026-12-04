# Lab 5: Reflection Questions

### 1. Which static analysis tool caught the most critical problems in `digital_wallet.py`, and why?
**Bandit** caught the most critical security defects because it scans the Python AST for insecure cryptographic primitives and unsafe stdlib calls. In particular, it flagged `B324` (High severity) for hashing the wallet PIN with weak SHA-1, `B306` (Medium severity) for using race-prone `tempfile.mktemp()`, `B105` for a hardcoded gateway secret, and `B311` for generating OTPs with `random.randint()` instead of `secrets`.

### 2. Why did the original program still run and produce plausible output despite having quality and security bugs?
Static issues such as weak hashing (`SHA-1`), hardcoded secrets, predictable PRNG OTPs, and mutable default lists (`log=[]`) do not raise runtime syntax or type errors during a single happy-path demo run. They only manifest as vulnerabilities under attack (brute-force/rainbow-table PIN cracking, OTP prediction, TOCTOU temp-file races) or subtle state corruption across repeated calls.

### 3. How do Pylint, Flake8, and Bandit complement each other?
- **Flake8** enforces lightweight PEP 8 formatting, whitespace, line length, and basic unused/undefined checks quickly.
- **Pylint** performs deeper semantic and design checks (docstrings, naming conventions, `dangerous-default-value`, `global-statement`, `unused-argument`) and computes an overall maintainability score (`5.69/10` -> `10.00/10`).
- **Bandit** specializes exclusively in security anti-patterns (CWE-mapped checks for weak crypto, hardcoded credentials, insecure randomness, and unsafe temp files).

### 4. What precautions are needed when fixing static analysis findings so behavior is preserved?
Always keep a baseline run of the program output before refactoring, verify edge cases (e.g., negative payment amounts, empty `GATEWAY_SECRET`, constant-time comparisons via `hmac.compare_digest`), and re-run both the application and all three static analyzers after every change to confirm behavior remains intact and no regressions were introduced.
