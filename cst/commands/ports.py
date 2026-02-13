import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

COMMON = {
    21: "FTP", 22: "SSH", 23: "TELNET", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 135: "MSRPC", 139: "NETBIOS", 143: "IMAP",
    443: "HTTPS", 445: "SMB", 3389: "RDP"
}

def _check(target: str, port: int, timeout: float):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        ok = (s.connect_ex((target, port)) == 0)
        return port, ok
    finally:
        s.close()

def run_port_scan(args):
    target = args.target
    start, end = map(int, args.ports.split("-"))
    ports = list(range(start, end + 1))

    # Faster defaults for Windows
    timeout = 0.15
    workers = 200

    print(f"Scanning {target} ports {start}-{end} (timeout={timeout}s, workers={workers})...")

    open_ports = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(_check, target, p, timeout) for p in ports]
        for fut in as_completed(futures):
            port, ok = fut.result()
            if ok:
                open_ports.append(port)

    open_ports.sort()
    if not open_ports:
        print("No open ports found.")
        return

    print("\nOpen ports:")
    for p in open_ports:
        svc = COMMON.get(p)
        if svc:
            print(f"  {p}/tcp OPEN ({svc})")
        else:
            print(f"  {p}/tcp OPEN")

    print(f"\nDone. Open ports found: {len(open_ports)}")
