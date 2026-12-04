"""Digital wallet demonstration refactored for static code analysis (Lab 5)."""

from datetime import datetime
import hashlib
import hmac
import os
import secrets
import tempfile

GATEWAY_SECRET = os.getenv("GATEWAY_SECRET", "")
WALLET_PIN = os.getenv("WALLET_PIN", "4321")
PIN_SALT = b"digital_wallet_lab5_salt"
wallet = {"balance": 0.0, "daily_limit": 1000.0}
transactions = []


def hash_pin(pin, salt=PIN_SALT):
    """Hash a wallet PIN using PBKDF2-HMAC-SHA256."""
    return hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, 200_000)


def add_money(amount, source="UPI", log=None):
    """Credit a positive amount to the wallet and record the transaction."""
    if amount <= 0:
        return False
    if log is None:
        log = []
    wallet["balance"] += amount
    transactions.append(
        {
            "type": "credit",
            "amount": amount,
            "party": source,
            "time": datetime.now().isoformat(),
        }
    )
    log.append(amount)
    return True


def set_daily_limit(new_limit):
    """Update the wallet daily spending limit."""
    if new_limit <= 0:
        raise ValueError("Daily limit must be positive.")
    wallet["daily_limit"] = float(new_limit)


def pay_merchant(merchant, amount, pin):
    """Process a merchant payment after constant-time PIN and limit checks."""
    if not hmac.compare_digest(hash_pin(pin), hash_pin(WALLET_PIN)):
        print("Wrong PIN for payment to", merchant)
        return False
    if (
        amount <= 0
        or amount > wallet["balance"]
        or amount > wallet["daily_limit"]
    ):
        print("Payment to", merchant, "declined")
        return False
    wallet["balance"] -= amount
    transactions.append(
        {
            "type": "debit",
            "amount": amount,
            "party": merchant,
            "time": datetime.now().isoformat(),
        }
    )
    return True


def mini_statement(count=3):
    """Print the most recent wallet transactions."""
    for entry in transactions[-count:]:
        print(entry["type"], entry["amount"], entry["party"])


def cashback_for(amount, merchant_type):
    """Calculate cashback reward based on merchant category."""
    if amount <= 0:
        return 0.0
    rate = 0.02 if merchant_type == "health" else 0.01
    return round(amount * rate, 2)


def check_gateway(secret):
    """Verify the supplied gateway secret in constant time."""
    if not GATEWAY_SECRET:
        return False
    return hmac.compare_digest(secret, GATEWAY_SECRET)


def receipt_path():
    """Create and return a safe temporary PDF receipt path."""
    with tempfile.NamedTemporaryFile(
        suffix=".pdf", delete=False
    ) as receipt_file:
        return receipt_file.name


def main():
    """Run the digital wallet demonstration."""
    otp = secrets.randbelow(900000) + 100000
    print("OTP sent:", otp)
    add_money(2000)
    add_money(500, "Card")
    add_money(-10)
    set_daily_limit(1500)
    pay_merchant("Coffee Corner", 180, "4321")
    pay_merchant("Book Store", 5000, "4321")
    pay_merchant("Grocery Mart", 350, "0000")
    pay_merchant("Pharmacy", 420, "4321")
    mini_statement()
    print("Cashback on 420:", cashback_for(420, "health"))
    print("Gateway check:", check_gateway("wrong"))  # should be False
    print("Final balance: Rs.", wallet["balance"])
    credit_amounts = [
        t["amount"] for t in transactions if t["type"] == "credit"
    ]
    print("Total credited:", sum(credit_amounts))


if __name__ == "__main__":
    main()
