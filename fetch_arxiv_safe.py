import requests
import feedparser
import json
import time
from datetime import datetime, timedelta

def fetch_papers(query, max_results=100, days_back=730):
    base_url = "http://export.arxiv.org/api/query"
    papers = []
    start = 0
    cutoff = datetime.now() - timedelta(days=days_back)
    # 将查询中的空格替换为 +，以便 URL 编码
    search_query = query.replace(" ", "+")
    
    while len(papers) < max_results:
        params = {
            "search_query": search_query,
            "start": start,
            "max_results": min(50, max_results - len(papers)),
            "sortBy": "submittedDate",
            "sortOrder": "descending"
        }
        print(f"请求 URL: {base_url}?search_query={search_query}&start={start}")
        try:
            resp = requests.get(base_url, params=params, timeout=30)
            if resp.status_code == 429:
                print("收到 HTTP 429（限流），等待 30 秒后重试...")
                time.sleep(30)
                continue
            if resp.status_code != 200:
                print(f"HTTP {resp.status_code}，等待 10 秒后重试...")
                time.sleep(10)
                continue
        except Exception as e:
            print(f"请求异常: {e}，等待 10 秒...")
            time.sleep(10)
            continue
        
        feed = feedparser.parse(resp.text)
        if not feed.entries:
            break
        
        for entry in feed.entries:
            published = datetime.strptime(entry.published, "%Y-%m-%dT%H:%M:%SZ")
            if published.date() < cutoff.date():
                continue
            papers.append({
                "id": entry.id,
                "title": entry.title,
                "abstract": entry.summary,
                "authors": [author.name for author in entry.authors],
                "published": published.isoformat(),
                "pdf_url": entry.link.replace("/abs/", "/pdf/") + ".pdf",
                "categories": [tag["term"] for tag in entry.tags]
            })
            if len(papers) >= max_results:
                break
        start += 50
        time.sleep(3)  # 每页之间等待3秒
    return papers

if __name__ == "__main__":
    # 更简单的查询（先保证能抓取到足够数量，后续可以用关键词过滤）
    QUERY = "cat:cs.CV"
    # 或者保留原查询（注意去掉多余括号）：
    # QUERY = "cat:cs.CV AND diffusion model AND image generation"
    
    print(f"开始抓取，查询: {QUERY}")
    papers = fetch_papers(QUERY, max_results=80)
    with open("papers_raw.json", "w", encoding="utf-8") as f:
        json.dump(papers, f, indent=2, ensure_ascii=False)
    print(f"成功抓取 {len(papers)} 篇论文，保存到 papers_raw.json")