# Lab 5: Static Code Analysis — Documented Issues

| Issue | Type | Line(s) | Description | Fix Approach |
| :--- | :--- | :---: | :--- | :--- |
| `B324` (`hashlib`) | Security (High) | 14 | Weak SHA-1 hash (`hashlib.sha1`) used for PIN verification | Replaced with salted `hashlib.pbkdf2_hmac("sha256", ..., 200_000)` and `hmac.compare_digest()` |
| `B306` (`mktemp`) | Security (Medium) | 60 | Deprecated and race-prone `tempfile.mktemp(suffix=".pdf")` | Replaced with `tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)` |
| `B105` (`hardcoded_password_string`) | Security (Low) | 6 | Hardcoded gateway secret `"sk_demo_wallet_0000"` in source code | Read `GATEWAY_SECRET` from environment via `os.getenv("GATEWAY_SECRET", "")` |
| `B311` (`random`) | Security (Low) | 64 | Predictable `random.randint(100000, 999999)` used to generate OTP | Replaced with cryptographically secure `secrets.randbelow(900000) + 100000` |
| `W0102` (`dangerous-default-value`) | Quality / Bug | 17 | Mutable default argument `log=[]` in `addMoney()` shared across calls | Changed default to `log=None` and initialized `log = []` inside the function |
| `W0603` (`global-statement`) | Maintainability | 28 | `global daily_limit` mutated module-level global state | Stored `"daily_limit"` inside the `wallet` dictionary and validated positive limits |
| `W0613` (`unused-argument`) | Quality | 50 | `merchantType` argument accepted by `cashbackFor()` was never used | Used `merchant_type` to apply 2% cashback for `"health"` and 1% otherwise |
| `C0103`, `C0114`, `C0116` | Style / Docs | 1–78 | Missing module/function docstrings and camelCase identifiers (`hashPin`, `addMoney`, etc.) | Added PEP 257 docstrings and converted identifiers to `snake_case` |
| `E261`, `E225`, `E231`, `E305` | Flake8 Style | 76–80 | Missing inline comment spacing, operator/comma whitespace, and blank lines before `main()` | Applied PEP 8 formatting and guarded entry point with `if __name__ == "__main__":` |
