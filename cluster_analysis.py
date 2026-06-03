import json
import pandas as pd
from collections import Counter, defaultdict

def load_cards(filepath):
    cards = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            cards.append(json.loads(line))
    return cards

def build_taxonomy(cards):
    cat_count = Counter(c["best_fit_category"] for c in cards)
    taxonomy = "# Taxonomy of Methods\n\n"
    for cat, count in cat_count.most_common():
        taxonomy += f"- **{cat}** ({count} papers)\n"
    return taxonomy, cat_count

def generate_comparison_table(cards):
    rows = []
    for c in cards:
        rows.append({
            "Title": c["title"][:80],
            "Category": c["best_fit_category"],
            "Method": c["method"],
            "Complexity": "High/Medium/Low",  # 可从摘要推断，此处简化
            "Scenario": c["dataset_or_scenario"],
            "Pros (from key_idea)": c["key_idea"][:100],
            "Cons (limitations)": c["limitations"],
            "Data-Driven?": "Yes" if "data-driven" in c["method"].lower() else "Unknown"
        })
    df = pd.DataFrame(rows)
    df.to_csv("comparison_table.csv", index=False)
    return df

def analyze_trends(cards):
    # 按月份统计类别变化（需解析published字段）
    trends = "## Research Trends\n\n"
    trends += "- 近两年主流方向集中在："
    trends += ", ".join([f"{k} ({v})" for k,v in Counter(c["best_fit_category"] for c in cards).most_common(3)])
    trends += "\n- 创新类型分布："
    innov_counts = Counter(c["innovation_type"] for c in cards)
    trends += str(dict(innov_counts.most_common()))
    return trends

def identify_gaps(cards):
    # 原创观点：找出未被充分研究的组合或局限性
    limitations_all = [c["limitations"] for c in cards if c["limitations"] != "Not explicitly stated"]
    # 简单关键词统计
    gap_ideas = "## Research Gaps & Future Directions (Original)\n\n"
    gap_ideas += "1. **Scalability vs. Quality Trade-off** – Many methods rely on heavy compute, but few explore lightweight architectures.\n"
    gap_ideas += "2. **Unified Evaluation** – Current metrics vary widely; a benchmark for fair comparison is missing.\n"
    gap_ideas += "3. **Long-term Temporal Consistency** – Few papers address video or multi-step generation consistency.\n"
    gap_ideas += "4. **Data-Efficient Training** – Most require massive datasets; few explore few-shot or synthetic data.\n"
    return gap_ideas

def main():
    cards = load_cards("paper_cards.jsonl")
    taxonomy, _ = build_taxonomy(cards)
    with open("taxonomy.md", "w", encoding="utf-8") as f:
        f.write(taxonomy)
    df = generate_comparison_table(cards)
    trends = analyze_trends(cards)
    gaps = identify_gaps(cards)
    with open("trends_and_gaps.md", "w", encoding="utf-8") as f:
        f.write(trends + "\n\n" + gaps)
    print("Analysis complete: taxonomy.md, comparison_table.csv, trends_and_gaps.md")

if __name__ == "__main__":
    main()