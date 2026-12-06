import os
import time
from datetime import datetime, timezone
import requests

URL = "https://exams.andhrauniversity.edu.in/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}


def main():
    proxy_url = os.environ.get("PROXY_URL", "").strip()
    proxies = {"http": proxy_url, "https": proxy_url} if proxy_url else None

    start = time.perf_counter()
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    mode = "proxy" if proxies else "direct"
    print(f"[{now_utc}] Pinging {URL} via {mode}...")

    try:
        resp = requests.get(URL, headers=HEADERS, proxies=proxies, timeout=(10, 20))
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"Status Code : {resp.status_code}")
        print(f"Elapsed Time: {elapsed_ms:.0f} ms")
        print(f"Bytes       : {len(resp.content)}")
    except requests.exceptions.RequestException as exc:
        print(f"Request Failed: {exc}")


if __name__ == "__main__":
    main()
