# final_report_generator.py
import datetime
import os
import pandas as pd


def dataframe_to_markdown(df: pd.DataFrame) -> str:
    columns = df.columns.tolist()
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join(["---"] * len(columns)) + " |"
    rows = []
    for row in df.itertuples(index=False):
        line = "| " + " | ".join(
            str(value).replace("\n", " ").replace("|", "\u2223") for value in row
        ) + " |"
        rows.append(line)
    return "\n".join([header, separator] + rows)


def load_comparison_table(csv_path: str, max_rows: int = 15) -> tuple[str, str]:
    if not os.path.exists(csv_path):
        return "", ""
    df = pd.read_csv(csv_path)
    summary_lines = []
    summary_lines.append(f"- Total rows: {len(df)}")
    if "Category" in df.columns:
        top_cats = df["Category"].value_counts().head(3)
        summary_lines.append(
            f"- Top categories: {', '.join([f'{cat} ({count})' for cat, count in top_cats.items()])}"
        )
    if "Data-Driven?" in df.columns:
        driven_counts = df["Data-Driven?"].value_counts().to_dict()
        summary_lines.append(f"- Data-driven methods: {driven_counts.get('Yes', 0)} / {len(df)}")
    if "Complexity" in df.columns:
        complexity_counts = df["Complexity"].value_counts().to_dict()
        summary_lines.append(f"- Complexity distribution: {', '.join([f'{k}: {v}' for k, v in complexity_counts.items()])}")

    display_columns = [col for col in ["Title", "Category", "Method", "Complexity", "Scenario", "Data-Driven?"] if col in df.columns]
    short_df = df[display_columns].copy()
    short_df = short_df.head(max_rows)
    if "Title" in short_df.columns:
        short_df["Title"] = short_df["Title"].str.slice(0, 40)
    if "Method" in short_df.columns:
        short_df["Method"] = short_df["Method"].str.slice(0, 60)
    if "Scenario" in short_df.columns:
        short_df["Scenario"] = short_df["Scenario"].str.slice(0, 60)

    return "\n".join(summary_lines), dataframe_to_markdown(short_df)


def generate_final_report(lang: str = "zh") -> str:
    is_zh = lang == "zh"
    report = f"# {'最终文献综述报告' if is_zh else 'Final Literature Review Report'}\n\n"
    report += f"**{'生成时间' if is_zh else 'Generated'}**: {datetime.datetime.now().strftime('%Y-%m-%d')}\n\n"
    report += f"## {'1. 方法分类与核心思路' if is_zh else '1. Taxonomy'}\n\n"

    with open("taxonomy.md", "r", encoding="utf-8") as f:
        taxonomy = f.read()
    if is_zh:
        taxonomy = taxonomy.replace("# Taxonomy of Methods", "# 方法分类与核心思路")
    report += taxonomy + "\n\n"

    report += f"## {'2. 方法对比表' if is_zh else '2. Method Comparison Table'}\n\n"
    report += (
        "以下直接插入表格摘要；请在附录中保留完整 `comparison_table.csv`。\n\n"
        if is_zh
        else "The following section embeds the key comparison table summary directly; keep full `comparison_table.csv` in the appendix.\n\n"
    )

    summary, table_md = load_comparison_table("comparison_table.csv")
    if summary:
        report += ("### 2.1 方法对比结论\n\n" if is_zh else "### 2.1 Key Comparison Insights\n\n")
        report += summary + "\n\n"
        report += table_md + "\n\n"
        if os.path.exists("comparison_table.csv"):
            report += (
                "*显示前 15 条记录，完整表格请参见 `comparison_table.csv`。*\n\n"
                if is_zh
                else "*Showing the first 15 records; see `comparison_table.csv` for the full table.*\n\n"
            )
    else:
        report += (
            "未找到 comparison_table.csv，建议先运行 cluster_analysis.py 生成对比表。\n\n"
            if is_zh
            else "comparison_table.csv was not found. Run cluster_analysis.py to create the comparison table.\n\n"
        )

    report += f"## {'3. 研究趋势' if is_zh else '3. Research Trends'}\n\n"
    with open("trends_and_gaps.md", "r", encoding="utf-8") as f:
        content = f.read()
    trends = content.split("## Research Gaps")[0]
    report += trends.replace("## Research Trends", "## 研究趋势") if is_zh else trends
    report += "\n\n"

    report += f"## {'4. 研究空白与未来方向（原创）' if is_zh else '4. Research Gaps & Future Directions (Original)'}\n\n"
    gaps = content.split("## Research Gaps")[1] if "## Research Gaps" in content else ""
    report += gaps.replace("## Research Gaps", "## 研究空白与未来方向（原创）") if is_zh else gaps
    report += "\n\n"

    report += f"## {'5. 系统实现与自动化流程' if is_zh else '5. System Implementation & Automation'}\n\n"
    report += (
        "- 数据来源：arXiv（主要关注 cs.CV 和 diffusion models）\n"
        "- 处理论文数量：50 余篇，涵盖方法、任务与实验设置。\n"
        "- 报告生成：包括 taxonomy、对比表、趋势分析与原创研究空白。\n"
        "- 自动化流程：fetch_arxiv.py -> generate_cards.py -> cluster_analysis.py -> final_report_generator.py。\n\n"
        if is_zh
        else "- Data source: arXiv (mainly cs.CV and diffusion models).\n"
        "- Papers processed: 50+ spanning methods, tasks, and experiments.\n"
        "- Report output: taxonomy, comparison table, trends analysis, and original research gaps.\n"
        "- Pipeline: fetch_arxiv.py -> generate_cards.py -> cluster_analysis.py -> final_report_generator.py.\n\n"
    )

    report += f"## {'6. 关键反思' if is_zh else '6. Critical Reflection'}\n\n"
    report += (
        "- 优势：自动化流程提升效率，结构化输出有助于快速把握文献全局。\n"
        "- 局限：当前方法仍依赖模型理解能力，部分论文细节可能需要手工校对。\n"
        "- 未来方向：补充统一基准评估、加强模型生成稳定性分析、探索少样本与节省算力的方案。\n"
        if is_zh
        else "- Strengths: automated pipeline improves efficiency and structured output helps grasp the literature overview quickly.\n"
        "- Limitations: current approach still depends on model interpretation; some paper details need human verification.\n"
        "- Future directions: add unified benchmark evaluation, strengthen stability analysis, and explore few-shot or compute-efficient approaches.\n"
    )

    return report


if __name__ == "__main__":
    for lang in ["zh", "en"]:
        filename = f"final_report_{lang}.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(generate_final_report(lang))
    with open("final_report.md", "w", encoding="utf-8") as f:
        f.write(generate_final_report("zh"))
    print("Final reports saved as final_report_zh.md, final_report_en.md, and final_report.md (zh default).")
