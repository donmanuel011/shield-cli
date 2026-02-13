import argparse
from cst.commands.ports import run_port_scan
from cst.commands.web import run_web_scan
from cst.commands.password import run_password_audit
from cst.commands.fim import fim_init, fim_check
from cst.commands.bruteforce import detect_bruteforce


def main():
    parser = argparse.ArgumentParser(
        prog="cst",
        description="Cyber Security Toolkit CLI"
    )

    subparsers = parser.add_subparsers(dest="command")

    # Scan command
    scan_parser = subparsers.add_parser("scan", help="Scanning tools")
    scan_sub = scan_parser.add_subparsers(dest="scan_type")

    # Port scan
    port_parser = scan_sub.add_parser("ports", help="Scan TCP ports")
    port_parser.add_argument("--target", required=True, help="Target IP")
    port_parser.add_argument("--ports", default="1-1024", help="Port range (e.g., 1-100)")
    port_parser.set_defaults(func=run_port_scan)

    # Web scan
    web_parser = scan_sub.add_parser("web", help="Basic web security header checks")
    web_parser.add_argument("--url", required=True, help="Example: https://example.com")
    web_parser.add_argument("--timeout", type=float, default=6.0, help="Request timeout seconds")
    web_parser.set_defaults(func=run_web_scan)

    # Password audit
    audit_parser = subparsers.add_parser("audit", help="Audit tools")
    audit_sub = audit_parser.add_subparsers(dest="audit_type", required=True)

    pwd_parser = audit_sub.add_parser("password", help="Password strength analyzer")
    pwd_parser.add_argument("--hash", choices=["none", "sha256", "bcrypt"], default="none")
    pwd_parser.add_argument("--common-list", default="data/common_passwords.txt")
    pwd_parser.set_defaults(func=run_password_audit)

    # FIM
    fim_parser = subparsers.add_parser("fim", help="File Integrity Monitoring")
    fim_sub = fim_parser.add_subparsers(dest="fim_type", required=True)

    fim_i = fim_sub.add_parser("init", help="Create baseline for a folder")
    fim_i.add_argument("--path", required=True)
    fim_i.set_defaults(func=fim_init)

    fim_c = fim_sub.add_parser("check", help="Check folder against baseline")
    fim_c.add_argument("--path", required=True)
    fim_c.set_defaults(func=fim_check)

    # Brute-force detection
    detect_parser = subparsers.add_parser("detect", help="Detection tools")
    detect_sub = detect_parser.add_subparsers(dest="det_type", required=True)

    bf_parser = detect_sub.add_parser("bruteforce", help="Detect brute-force attempts from logs")
    bf_parser.add_argument("--log", required=True, help="Path to log file")
    bf_parser.add_argument("--threshold", type=int, default=10, help="Min failures to flag IP")
    bf_parser.set_defaults(func=detect_bruteforce)




    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
