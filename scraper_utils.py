from datetime import datetime, timedelta, timezone
import json
import os
import re
import time
import urllib.request
from bs4 import BeautifulSoup

try:
    import requests
except ImportError:
    requests = None

JST = timezone(timedelta(hours=9))
DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")

# 1件も価格を取得できなかったときの終了コード（run_scrape.bat が例外終了の 1 と区別する）
EXIT_NO_PRICES = 3

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ja,en-US;q=0.9,en;q=0.8",
}


def now_jst_str():
    return datetime.now(JST).strftime("%Y-%m-%d %H:%M:%S")


def create_session():
    if requests is None:
        return None
    session = requests.Session()
    session.headers.update(HEADERS)
    return session


def load_data(path=DATA_PATH):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except FileNotFoundError:
        return {}
    except Exception as e:
        print(f"Warning: data.json の読み込みに失敗しました ({e})")
        return {}


def save_data(data, path=DATA_PATH):
    tmp_path = f"{path}.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp_path, path)


def _extract_item_name(soup):
    h1 = soup.find("h1")
    if h1:
        text = h1.get_text(" ", strip=True)
        text = re.sub(r"\s*の?相場.*$", "", text).strip()
        if text:
            return text
    if soup.title and soup.title.string:
        title = soup.title.string.strip()
        title = re.split(r"\s*[|｜\-–—]\s*", title)[0]
        title = re.sub(r"\s*の?相場.*$", "", title).strip()
        if title:
            return title
    return None


def _extract_7day_average(soup):
    for tr in soup.find_all("tr"):
        tds = tr.find_all(["th", "td"])
        if len(tds) >= 2:
            label = tds[0].get_text(" ", strip=True)
            if "7日" in label and "出品" not in label:
                price_text = re.sub(r"[,GＧ\s円]", "", tds[1].get_text())
                if price_text.isdigit():
                    return int(price_text)

    # カード表示では出品数（「7日間平均 194品」）と価格（「7日間平均 513,200G」）が
    # 同じラベルで並ぶため、直後の数値に G が付くものだけを価格とみなす
    page_text = soup.get_text(" ", strip=True)
    match = re.search(r"7日間?の?平均値?\s*[:：]?\s*([\d,]+)\s*[GＧ]", page_text)
    if match:
        digits = match.group(1).replace(",", "")
        if digits.isdigit():
            return int(digits)
    return None


def _http_get_text(url, session=None, timeout=30):
    if requests is not None:
        client = session or requests
        res = client.get(url, headers=HEADERS if session is None else None, timeout=timeout)
        return res.status_code, res.text
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", errors="replace")


def fetch_item_info(url, session=None, timeout=30, retries=2, retry_delay=1.5):
    """Fetch 7-day average price and item name from a dqx-souba item page."""
    for attempt in range(retries + 1):
        try:
            status, html = _http_get_text(url, session=session, timeout=timeout)
            if status != 200:
                print(f"Error: Status code {status} for {url}")
            else:
                soup = BeautifulSoup(html, "html.parser")
                price = _extract_7day_average(soup)
                name = _extract_item_name(soup)
                if price is not None:
                    return price, name
        except Exception as e:
            print(f"Exception ({url}): {e}")

        if attempt < retries:
            time.sleep(retry_delay * (attempt + 1))

    return None, None


def get_7day_average(url, session=None, timeout=30, retries=2):
    price, _ = fetch_item_info(url, session=session, timeout=timeout, retries=retries)
    return price
