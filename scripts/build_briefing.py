import datetime
import json
from pathlib import Path
import feedparser

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "briefing.json"
TEMPLATE_PATH = ROOT / "templates" / "index.template.html"
OUT_HTML = ROOT / "index.html"

FEEDS = [
    ("경제·증시", "https://news.google.com/rss/search?q=%EA%B2%BD%EC%A0%9C+%EC%A6%9D%EC%8B%9C&hl=ko&gl=KR&ceid=KR:ko"),
    ("정치·외교", "https://news.google.com/rss/search?q=%EC%A0%95%EC%B9%98+%EC%99%B8%EA%B5%90&hl=ko&gl=KR&ceid=KR:ko"),
]

def fetch_news(limit: int = 10):
    items = []
    seen = set()
    for category, url in FEEDS:
        parsed = feedparser.parse(url)
        for entry in parsed.entries:
            title = (entry.get("title") or "").strip()
            link = (entry.get("link") or "").strip()
            if not title or title in seen:
                continue
            seen.add(title)
            items.append({
                "category": category,
                "title": title,
                "link": link,
                "published": (entry.get("published") or "").strip(),
            })
            if len(items) >= limit:
                return items
    return items

def load_watchlist():
    if DATA_PATH.exists():
        try:
            prev = json.loads(DATA_PATH.read_text(encoding="utf-8"))
            if prev.get("watchlist_top5"):
                return prev["watchlist_top5"][:5]
        except Exception:
            pass
    return [
        {"name": "엔비디아", "market": "미국", "basis": "AI 인프라 이슈 추적"},
        {"name": "마이크로소프트", "market": "미국", "basis": "클라우드·엔터프라이즈 수요"},
        {"name": "퀄컴", "market": "미국", "basis": "온디바이스 AI 모멘텀"},
        {"name": "삼성전자", "market": "국내", "basis": "메모리·파운드리 업황"},
        {"name": "한화에어로스페이스", "market": "국내", "basis": "방산 수주 잔고"},
    ]

def main():
    now_kst = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    news = fetch_news(limit=10)
    if not news and DATA_PATH.exists():
        try:
            news = json.loads(DATA_PATH.read_text(encoding="utf-8")).get("news_top10", [])
        except Exception:
            news = []

    payload = {
        "updated_at_kst": now_kst.strftime("%Y-%m-%d %H:%M KST"),
        "disclaimer": "자동 수집된 요약 및 관심 종목 목록이며 투자자문·매수 권유가 아닙니다.",
        "news_top10": news,
        "watchlist_top5": load_watchlist(),
    }

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    embedded = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = template.replace("/*__BRIEFING_DATA__*/null", embedded)
    OUT_HTML.write_text(html, encoding="utf-8")

if __name__ == "__main__":
    main()
