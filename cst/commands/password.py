import getpass
import math
import hashlib
import os

def _estimate_charset(pw: str) -> int:
    has_lower = any("a" <= c <= "z" for c in pw)
    has_upper = any("A" <= c <= "Z" for c in pw)
    has_digit = any(c.isdigit() for c in pw)
    has_symbol = any(not c.isalnum() for c in pw)

    size = 0
    if has_lower: size += 26
    if has_upper: size += 26
    if has_digit: size += 10
    if has_symbol: size += 33  # rough printable symbol set

    return max(size, 1)

def _entropy_bits(pw: str) -> float:
    charset = _estimate_charset(pw)
    return len(pw) * math.log2(charset)

def _load_common_passwords(path: str) -> set[str]:
    if not os.path.exists(path):
        return set()
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return {line.strip() for line in f if line.strip() and not line.startswith("#")}

def run_password_audit(args):
    common_list_path = getattr(args, "common_list", "data/common_passwords.txt")
    mode = getattr(args, "hash", "none")

    print("\nPassword Audit\n")

    pw = getpass.getpass("Enter password (hidden): ")

    # Length checks
    if len(pw) < 8:
        print("[FAIL] Length < 8 (too weak)")
    elif len(pw) < 12:
        print("[WARN] Length 8–11 (okay, but 12+ recommended)")
    else:
        print("[PASS] Length >= 12")

    # Entropy
    bits = _entropy_bits(pw)
    if bits < 35:
        print(f"[FAIL] Entropy low: {bits:.1f} bits")
    elif bits < 55:
        print(f"[WARN] Entropy medium: {bits:.1f} bits")
    else:
        print(f"[PASS] Entropy strong: {bits:.1f} bits")

    # Common password check
    common = _load_common_passwords(common_list_path)
    if common and pw in common:
        print("[FAIL] Found in common password list")
    else:
        print("[PASS] Not found in common password list" if common else "[INFO] Common list not found; skipped")

    # Optional hashing
    if mode == "sha256":
        h = hashlib.sha256(pw.encode("utf-8")).hexdigest()
        print(f"[INFO] SHA-256: {h}")

    elif mode == "bcrypt":
        try:
            import bcrypt
            hashed = bcrypt.hashpw(pw.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
            print(f"[INFO] bcrypt: {hashed}")
        except Exception as e:
            print("[WARN] bcrypt not available. Install with: pip install bcrypt")
            print("       Error:", e)

    print("\nDone.\n")
