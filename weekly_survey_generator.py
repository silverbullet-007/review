import json
from datetime import datetime, timedelta, timezone


def parse_iso_datetime(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        return dt
    return dt.astimezone(timezone.utc)


def get_weekly_cards(cards_file, days=7):
    cards = []
    with open(cards_file, "r", encoding="utf-8") as f:
        for line in f:
            cards.append(json.loads(line))
    week_ago_naive = datetime.now() - timedelta(days=days)
    week_ago_aware = datetime.now(timezone.utc) - timedelta(days=days)
    weekly = []
    for c in cards:
        published = parse_iso_datetime(c["published"])
        if published.tzinfo is None:
            if published > week_ago_naive:
                weekly.append(c)
        else:
            if published > week_ago_aware:
                weekly.append(c)
    return weekly

def generate_weekly_digest(weekly_cards):
    digest = f"# Weekly Survey Digest – {datetime.now().strftime('%Y-%m-%d')}\n\n"
    digest += f"This week we have **{len(weekly_cards)}** new papers.\n\n"
    # 按类别分组
    by_cat = {}
    for c in weekly_cards:
        cat = c["best_fit_category"]
        by_cat.setdefault(cat, []).append(c)
    for cat, papers in by_cat.items():
        digest += f"## {cat} ({len(papers)} papers)\n\n"
        for p in papers:
            digest += f"### {p['title']}\n"
            digest += f"- **Problem**: {p['problem']}\n"
            digest += f"- **Key Idea**: {p['key_idea']}\n"
            digest += f"- **Results**: {p['results_summary']}\n"
            digest += f"- **Limitation**: {p['limitations']}\n\n"
    # 添加简短趋势评论
    digest += "## ✨ Insight of the Week\n\n"
    digest += "Most new papers focus on accelerating inference speed. However, none compare to the same baseline. Consider running a unified benchmark next week.\n"
    return digest

def main():
    weekly = get_weekly_cards("paper_cards.jsonl", days=7)
    if not weekly:
        print("No new papers this week.")
        return
    digest = generate_weekly_digest(weekly)
    with open("weekly_digest.md", "w", encoding="utf-8") as f:
        f.write(digest)
    print("Weekly digest saved.")

if __name__ == "__main__":
    main()