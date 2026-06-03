import streamlit as st
import subprocess
import json
import os
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="AI文献综述系统", layout="wide")

st.title("📚 AI 辅助自动化文献综述系统")
st.markdown("**简洁布局，主控件居中显示，聚焦自动化文献综述流程。**")
st.write("---")

with st.sidebar:
    st.header("快速说明")
    st.write("1. 在中间区域输入研究方向。\n2. 设置论文数量。\n3. 点击生成按钮开始自动化流程。")
    st.write("---")
    st.write("生成完成后，页面中间区域会展示可视化结果与报告摘要。")

col1, center_col, col3 = st.columns([1, 2, 1])
with center_col:
    with st.form("generate_form"):
        st.subheader("开始生成自动化综述")
        research_topic = st.text_input("研究方向", "cat:cs.AI AND (large language model)")
        max_papers = st.slider("论文数量", 20, 100, 50)
        language = st.radio("报告语言", ["中文", "English"], index=0, horizontal=True)
        start_generation = st.form_submit_button("🚀 生成综述")

    language_code = "zh" if language == "中文" else "en"
    is_english = language_code == "en"

    if start_generation:
        with st.status("正在生成文献综述...", expanded=True) as status:
            status.update(label="阶段 1/4：抓取最新论文", state="running")
            fetch_result = subprocess.run(
                ["python", "fetch_arxiv.py", "--query", research_topic, "--max", str(max_papers)],
                capture_output=True,
                text=True,
            )

            status.update(label="阶段 2/4：生成论文卡片", state="running")
            generate_result = subprocess.run(
                ["python", "generate_cards.py"],
                capture_output=True,
                text=True,
            )

            status.update(label="阶段 3/4：生成对比报告与趋势分析", state="running")
            cluster_result = subprocess.run(
                ["python", "cluster_analysis.py"],
                capture_output=True,
                text=True,
            )

            status.update(label="阶段 4/4：生成中英文最终报告", state="running")
            final_result = subprocess.run(
                ["python", "final_report_generator.py"],
                capture_output=True,
                text=True,
            )

            if all(r.returncode == 0 for r in [fetch_result, generate_result, cluster_result, final_result]):
                status.success("✅ 综述生成完成。请向下滚动查看结果与报告。")
                st.session_state['report_ready'] = True
            else:
                status.error("❌ 生成失败，请查看下方错误信息。")
                st.error("fetch_arxiv stderr:\n" + fetch_result.stderr)
                st.error("generate_cards stderr:\n" + generate_result.stderr)
                st.error("cluster_analysis stderr:\n" + cluster_result.stderr)
                st.error("final_report_generator stderr:\n" + final_result.stderr)

    if os.path.exists("paper_cards.jsonl"):
        st.write("---")
        papers = []
        with open("paper_cards.jsonl", "r", encoding="utf-8") as f:
            for line in f:
                papers.append(json.loads(line))
        df = pd.DataFrame(papers)
        cat_counts = df['best_fit_category'].value_counts().reset_index()
        cat_counts.columns = ['分类', '论文数量']

        tabs = st.tabs(["Paper Cards" if is_english else "论文卡片",
                          "Research Topics" if is_english else "研究主题",
                          "Method Comparison" if is_english else "方法对比",
                          "Summary" if is_english else "报告摘要",
                          "Weekly Digest" if is_english else "本周更新"])
        with tabs[0]:
            st.subheader("Paper Cards" if is_english else "论文卡片展示")
            st.markdown("This section shows structured cards for each paper, including problem, key idea, and limitations." if is_english else "本节展示每篇论文的结构化卡片，包括问题、核心思想和局限。")
            categories = sorted(df['best_fit_category'].dropna().unique().tolist())
            selected_category = st.selectbox("Category" if is_english else "类别", ["All" if is_english else "全部"] + categories)
            max_display = st.slider("Max cards to show" if is_english else "最大展示卡片数", 5, 50, 10)

            filtered = papers
            if selected_category not in ["All", "全部"]:
                filtered = [p for p in papers if p.get('best_fit_category') == selected_category]

            page_size = 10
            total_pages = max(1, (len(filtered) + page_size - 1) // page_size)
            
            col_page_left, col_page_mid, col_page_right = st.columns([1, 2, 1])
            with col_page_mid:
                page_idx = st.number_input(
                    "Page" if is_english else "页码",
                    min_value=1,
                    max_value=total_pages,
                    value=1,
                    step=1,
                    help="Select which page of cards to display."
                )
            st.markdown(f"**{len(filtered)} {'cards found' if is_english else '个卡片'}，{'showing page' if is_english else '当前第'} {page_idx}/{total_pages}**")

            start = (page_idx - 1) * page_size
            end = start + page_size
            page_cards = filtered[start:end]

            for row_start in range(0, len(page_cards), 2):
                cols = st.columns(2, gap="medium")
                for col_idx in range(2):
                    idx = row_start + col_idx
                    if idx >= len(page_cards):
                        continue
                    card = page_cards[idx]
                    title = card.get('title', 'Untitled')
                    paper_url = card.get('pdf_url') or card.get('id') or ''
                    category = card.get('best_fit_category', 'N/A')
                    with cols[col_idx]:
                        with st.expander(f"📄 {title[:50]}{'...' if len(title) > 50 else ''}", expanded=False):
                            if paper_url:
                                st.markdown(f"**[{'🔗 Open Paper' if is_english else '🔗 打开论文'}]({paper_url})**")
                            st.markdown(f"**{'Category' if is_english else '类别'}**: {category}")
                            st.markdown(f"**{'Confidence' if is_english else '置信度'}**: {card.get('confidence_level', 'N/A')}")
                            st.markdown(f"**{'Authors' if is_english else '作者'}**: {', '.join(card.get('authors', []))[:100]}...")
                            st.markdown(f"**{'Published' if is_english else '发表时间'}**: {card.get('published', '')}")
                            st.write("---")
                            st.markdown(f"**{'Problem' if is_english else '问题'}**: {card.get('problem', '')}")
                            st.markdown(f"**{'Key Idea' if is_english else '核心思想'}**: {card.get('key_idea', '')}")
                            st.markdown(f"**{'Method' if is_english else '方法'}**: {card.get('method', '')}")
                            st.markdown(f"**{'Scenario / Dataset' if is_english else '场景 / 数据集'}**: {card.get('dataset_or_scenario', '')}")
                            st.markdown(f"**{'Metrics' if is_english else '评价指标'}**: {card.get('metrics', '')}")
                            st.markdown(f"**{'Results' if is_english else '结果摘要'}**: {card.get('results_summary', '')}")
                            st.markdown(f"**{'Limitations' if is_english else '局限'}**: {card.get('limitations', '')}")

        with tabs[1]:
            st.subheader("Research Topics" if is_english else "研究主题分布")
            st.markdown("This section shows the category distribution of the fetched papers to help you grasp the main directions quickly." if is_english else "本节展示当前抓取论文的类别分布情况，帮助您快速把握主要方向。")
            fig = px.bar(cat_counts, x='分类', y='论文数量', title='Research Topics' if is_english else '研究主题分布', color='论文数量')
            st.plotly_chart(fig, use_container_width=True)

        with tabs[2]:
            st.subheader("Method Comparison" if is_english else "方法对比表")
            st.markdown("Below is a brief comparison of key methods, categories, and strengths. For full details, download the final report." if is_english else "以下为关键方法、类别和优势简要对比，更多内容请下载完整报告。")
            comparison_df = pd.read_csv("comparison_table.csv", encoding="utf-8")
            st.dataframe(comparison_df.head(10), use_container_width=True)

        def read_text_file(path):
            for encoding in ("utf-8", "utf-8-sig", "gbk", "cp936"):
                try:
                    with open(path, "r", encoding=encoding) as f:
                        return f.read()
                except UnicodeDecodeError:
                    continue
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                return f.read()

        def parse_markdown_sections(text):
            lines = text.splitlines()
            sections = []
            current = {"title": "摘要", "content": []}
            for line in lines:
                if line.strip().startswith("## "):
                    if current["content"]:
                        sections.append(current)
                    current = {"title": line.strip().lstrip("# "), "content": []}
                elif line.strip().startswith("### "):
                    if current["content"]:
                        sections.append(current)
                    current = {"title": line.strip().lstrip("# "), "content": []}
                else:
                    current["content"].append(line)
            if current["content"]:
                sections.append(current)
            if not sections:
                paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
                for idx, para in enumerate(paragraphs, 1):
                    sections.append({"title": f"摘要段落 {idx}", "content": [para]})
            return sections

        with tabs[3]:
            st.subheader("Summary" if is_english else "趋势与结论摘要")
            if os.path.exists("trends_and_gaps.md"):
                if is_english and os.path.exists("final_report_en.md"):
                    st.markdown(read_text_file("final_report_en.md"))
                else:
                    st.markdown(read_text_file("trends_and_gaps.md"))
            else:
                st.info("Please run the generation process first." if is_english else "尚未生成趋势与结论摘要，请先运行生成流程。")

        with tabs[4]:
            st.subheader("Weekly Digest" if is_english else "本周更新摘要")
            if os.path.exists("weekly_digest.md"):
                weekly_text = read_text_file("weekly_digest.md")
                sections = parse_markdown_sections(weekly_text)
                page_size = 2
                pages = [sections[i:i + page_size] for i in range(0, len(sections), page_size)]
                page_tabs = st.tabs([f"Page {i + 1}" if is_english else f"第 {i + 1} 页" for i in range(len(pages))])
                for page_idx, page in enumerate(pages):
                    with page_tabs[page_idx]:
                        for section in page:
                            st.markdown(f"### {section['title']}")
                            st.markdown("\n".join(section['content']))
                            st.write("---")
            else:
                st.info("Please run the generation process first." if is_english else "尚未生成本周更新摘要，请先运行生成流程。")

    zh_report = "final_report_zh.md"
    en_report = "final_report_en.md"
    if os.path.exists(zh_report) or os.path.exists(en_report):
        st.write("---")
        st.subheader("最终报告下载")
        if os.path.exists(zh_report):
            st.download_button(
                label="📥 下载中文最终报告",
                data=read_text_file(zh_report),
                file_name=f"literature_review_zh_{datetime.now().strftime('%Y%m%d')}.md",
                mime="text/markdown",
            )
        if os.path.exists(en_report):
            st.download_button(
                label="📥 Download English Final Report",
                data=read_text_file(en_report),
                file_name=f"literature_review_en_{datetime.now().strftime('%Y%m%d')}.md",
                mime="text/markdown",
            )
        st.info("已生成中英文两份最终报告，您可分别下载。")
    else:
        st.info("尚未生成最终报告，请先运行生成流程。")
