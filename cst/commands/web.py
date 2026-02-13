import ssl
import urllib.request
import urllib.parse

SEC_HEADERS = {
    "Strict-Transport-Security": "HSTS missing (recommended for HTTPS).",
    "Content-Security-Policy": "CSP missing (helps mitigate XSS).",
    "X-Frame-Options": "X-Frame-Options missing (clickjacking protection).",
    "X-Content-Type-Options": "X-Content-Type-Options missing (nosniff).",
    "Referrer-Policy": "Referrer-Policy missing (privacy improvement).",
    "Permissions-Policy": "Permissions-Policy missing (controls browser features).",
}

def run_web_scan(args):
    url = args.url.strip()
    timeout = getattr(args, "timeout", 6.0)

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urllib.parse.urlparse(url)
    scheme = parsed.scheme.lower()

    print(f"\nWeb Scan: {url}\n")

    # Scheme check
    if scheme == "http":
        print("[FAIL] Uses HTTP (not encrypted). Consider HTTPS.")
    else:
        print("[PASS] Uses HTTPS")

    # Request + headers
    try:
        ctx = ssl.create_default_context()
        req = urllib.request.Request(url, headers={"User-Agent": "cst-web-scan/1.0"})
        with urllib.request.urlopen(req, timeout=timeout, context=ctx if scheme == "https" else None) as resp:
            headers = {k: v for k, v in resp.getheaders()}

            server = headers.get("Server")
            if server:
                print(f"[WARN] Server header exposed: {server}")
            else:
                print("[PASS] Server header not exposed (or hidden)")

            # Security headers check
            print("\nSecurity Headers:")
            for h, msg in SEC_HEADERS.items():
                if h in headers:
                    print(f"  [PASS] {h}: {headers[h]}")
                else:
                    print(f"  [WARN] {h}: {msg}")

    except Exception as e:
        print("[FAIL] Request failed:", e)

    print("\nDone.\n")
