import re
from collections import Counter

# Patterns for common Linux auth logs (and many sample logs)
FAILED_PATTERNS = [
    re.compile(r"Failed password for .* from (?P<ip>\d+\.\d+\.\d+\.\d+)"),
    re.compile(r"Invalid user .* from (?P<ip>\d+\.\d+\.\d+\.\d+)"),
    re.compile(r"authentication failure.*rhost=(?P<ip>\d+\.\d+\.\d+\.\d+)"),
]

def detect_bruteforce(args):
    log_path = args.log
    threshold = args.threshold

    print(f"\nBruteforce Detection: {log_path}\n")

    counts = Counter()
    total = 0

    try:
        with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                for pat in FAILED_PATTERNS:
                    m = pat.search(line)
                    if m:
                        ip = m.group("ip")
                        counts[ip] += 1
                        total += 1
                        break
    except Exception as e:
        print("[FAIL] Could not read log:", e)
        return

    print(f"Total failed auth events matched: {total}")

    suspicious = [(ip, c) for ip, c in counts.most_common() if c >= threshold]
    if not suspicious:
        print(f"No IPs crossed threshold (>= {threshold}).\n")
        return

    print(f"\nSuspicious IPs (>= {threshold} failures):")
    for ip, c in suspicious:
        print(f"  {ip:15}  {c} failures")

    print("\nDone.\n")
