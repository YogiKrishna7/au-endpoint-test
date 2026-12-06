from datetime import datetime, timezone
import os
import time
from bs4 import BeautifulSoup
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
    mode = f"proxy ({proxy_url.split('@')[-1]})" if proxy_url else "direct"
    print(f"[{now_utc}] Pinging {URL} via {mode} ...")

    try:
        resp = requests.get(
            URL,
            headers=HEADERS,
            proxies=proxies,
            timeout=(10, 20),
        )
        elapsed_ms = (time.perf_counter() - start) * 1000

        print(f"Status Code : {resp.status_code}")
        print(f"Elapsed Time: {elapsed_ms:.0f} ms")
        print(f"Final URL   : {resp.url}")
        print(f"Bytes       : {len(resp.content)}")

        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")
        tables = soup.find_all("table")
        tbody_rows = soup.select("table tbody tr")
        all_rows = soup.select("table tr")

        print(f"Tables found: {len(tables)}")
        print(f"tbody rows  : {len(tbody_rows)} (all tr: {len(all_rows)})")

        for idx, table in enumerate(tables):
            rows = table.select("tbody tr") or table.select("tr")
            first_text = (
                " | ".join(
                    td.get_text(" ", strip=True)
                    for td in rows[0].find_all(["td", "th"])
                )
                if rows
                else "EMPTY"
            )
            print(f"  Table {idx + 1}: {len(rows)} rows | sample: {first_text[:110]}")

    except requests.exceptions.ProxyError as exc:
        print(f"Proxy Error: {exc}")
    except requests.exceptions.SSLError as exc:
        print(f"SSL Error: {exc}")
    except requests.exceptions.Timeout as exc:
        print(f"Timeout Error: {exc}")
    except requests.exceptions.RequestException as exc:
        print(f"Request Failed: {exc}")


if __name__ == "__main__":
    main()
