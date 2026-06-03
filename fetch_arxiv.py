import arxiv
import json
import requests
from datetime import datetime, timedelta
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception
from arxiv import HTTPError

def is_429_or_network(e):
    """判断是否是可重试的错误：429/503 或网络异常"""
    if isinstance(e, HTTPError) and getattr(e, "status", None) in {429, 503}:
        return True
    if isinstance(e, requests.exceptions.RequestException):
        return True
    return False

@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=1, max=30),
    retry=retry_if_exception(is_429_or_network)
)
def fetch_with_retry(client, search):
    return list(client.results(search))

def fetch_recent_papers(query, max_results=150, days_back=730):
    client = arxiv.Client(
        page_size=50,
        delay_seconds=10.0,
        num_retries=3   # 允许库内部小幅重试，同时我们也做全局重试
    )
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )
    try:
        results = fetch_with_retry(client, search)
    except Exception as e:
        print(f"抓取失败: {e}")
        return []
    
    cutoff = datetime.now() - timedelta(days=days_back)
    papers = []
    for r in results:
        if r.published.date() < cutoff.date():
            continue
        papers.append({
            "id": r.entry_id,
            "title": r.title,
            "abstract": r.summary,
            "authors": [a.name for a in r.authors],
            "published": r.published.isoformat(),
            "pdf_url": r.pdf_url,
            "categories": r.categories
        })
    return papers

if __name__ == "__main__":
    QUERY = "cat:cs.CV"
    papers = fetch_recent_papers(QUERY, max_results=80)
    with open("papers_raw.json", "w", encoding="utf-8") as f:
        json.dump(papers, f, indent=2, ensure_ascii=False)
    print(f"抓取到 {len(papers)} 篇论文")