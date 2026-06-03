#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_cards.py (DeepSeek 版本)
读取 papers_raw.json，调用 DeepSeek API 为每篇论文生成结构化卡片，
输出 paper_cards.jsonl（每行一个 JSON 卡片）。
支持断点续传、自动重试。
"""

import json
import os
import time
import logging
import argparse
from typing import Dict, List, Optional
from openai import OpenAI, RateLimitError, APIError
from tenacity import (
    retry,
    stop_after_attempt,
    wait_random_exponential,
    retry_if_exception_type,
)

# ==================== 配置 ====================
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
if not DEEPSEEK_API_KEY:
    raise ValueError("请设置环境变量 DEEPSEEK_API_KEY")

# 初始化 DeepSeek 客户端（兼容 OpenAI）
client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com"
)
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")  # 或 deepseek-v4-pro

# 请求间隔（秒），避免限流
REQUEST_DELAY_SEC = 1.0

# 日志配置
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# ==================== System Prompt（严格禁止虚构）====================
SYSTEM_PROMPT = """You are an expert research assistant. Extract the following fields from the paper's title and abstract. 
If a field is NOT mentioned in the abstract, write exactly "Not explicitly stated". 
Do NOT invent any information, do NOT guess, do NOT fill with common knowledge.

Output ONLY valid JSON, no extra text.

Fields:
{
    "title": "exact title as given",
    "problem": "what problem does this paper solve?",
    "key_idea": "core idea or main contribution",
    "method": "brief description of methodology",
    "dataset_or_scenario": "datasets, environments, or scenarios used for evaluation",
    "metrics": "evaluation metrics used (e.g., accuracy, F1, perplexity, inference time)",
    "results_summary": "main quantitative or qualitative results reported",
    "innovation_type": "choose one of: new_model, new_loss, new_application, optimization, survey, benchmark, theory, other",
    "limitations": "any limitations mentioned by authors (if none, write 'Not explicitly stated')",
    "best_fit_category": "assign a short category name (e.g., 'Diffusion Sampling', 'LLM Fine-tuning', 'Retrieval Augmentation')",
    "confidence_level": "high / medium / low (based on how clearly the abstract describes the field)"
}

Important rules:
- If the abstract does not contain enough information for a field, use "Not explicitly stated".
- The "best_fit_category" should be derived from the paper's focus, even if not explicitly written.
- Confidence level: high = all key aspects clear; medium = some ambiguity; low = very vague abstract.
- Do NOT make up numbers, datasets, or results."""

# ==================== LLM 调用封装（带重试）====================
@retry(
    stop=stop_after_attempt(3),
    wait=wait_random_exponential(multiplier=1, max=10),
    retry=retry_if_exception_type((RateLimitError, APIError, ConnectionError)),
)
def call_deepseek(prompt: str) -> str:
    """调用 DeepSeek API，返回 JSON 字符串"""
    try:
        response = client.chat.completions.create(
            model=DEEPSEEK_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.0,
            timeout=60.0,
        )
        return response.choices[0].message.content
    except RateLimitError as e:
        logger.warning(f"Rate limit hit: {e}. Retrying...")
        raise  # tenacity 会重试
    except APIError as e:
        logger.warning(f"API error: {e}. Retrying...")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise

def generate_card_with_retry(title: str, abstract: str) -> Dict:
    """生成单篇论文的卡片，带解析失败回退"""
    prompt = f"Title: {title}\n\nAbstract: {abstract}"
    raw = call_deepseek(prompt)
    # 提取 JSON
    try:
        start = raw.find('{')
        end = raw.rfind('}') + 1
        if start != -1 and end != 0:
            json_str = raw[start:end]
            card = json.loads(json_str)
        else:
            raise ValueError("No JSON object found")
    except (json.JSONDecodeError, ValueError) as e:
        logger.error(f"JSON parse error for '{title[:50]}...': {e}")
        logger.debug(f"Raw response: {raw[:500]}")
        # 返回占位卡片，但不虚构信息
        card = {
            "title": title,
            "problem": "ERROR: JSON parsing failed",
            "key_idea": "ERROR",
            "method": "ERROR",
            "dataset_or_scenario": "ERROR",
            "metrics": "ERROR",
            "results_summary": "ERROR",
            "innovation_type": "other",
            "limitations": "ERROR",
            "best_fit_category": "parse_error",
            "confidence_level": "low"
        }
    # 确保所有必要字段存在
    required_fields = ["title", "problem", "key_idea", "method", "dataset_or_scenario",
                       "metrics", "results_summary", "innovation_type", "limitations",
                       "best_fit_category", "confidence_level"]
    for f in required_fields:
        if f not in card:
            card[f] = "Not explicitly stated"
    return card

# ==================== 主流程 ====================
def load_existing_cards(output_file: str) -> Dict[str, Dict]:
    """加载已生成的卡片，用于断点续传（按 id 索引）"""
    existing = {}
    if os.path.exists(output_file):
        with open(output_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    card = json.loads(line)
                    if "id" in card:
                        existing[card["id"]] = card
    return existing

def save_card(output_file: str, card: Dict):
    """追加一张卡片到 jsonl 文件"""
    with open(output_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(card, ensure_ascii=False) + "\n")

def main():
    parser = argparse.ArgumentParser(description="Generate paper cards from raw papers JSON")
    parser.add_argument("--force", action="store_true", help="Force regenerate all cards (overwrite existing output)")
    parser.add_argument("--input", default="papers_raw.json", help="Input raw papers JSON file")
    parser.add_argument("--output", default="paper_cards.jsonl", help="Output JSONL file for cards")
    args = parser.parse_args()

    input_file = args.input
    output_file = args.output
    if not os.path.exists(input_file):
        logger.error(f"Input file {input_file} not found. Run fetch_arxiv.py first.")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        papers = json.load(f)

    logger.info(f"Loaded {len(papers)} papers from {input_file}")

    if args.force:
        if os.path.exists(output_file):
            logger.info(f"--force specified: removing existing output file {output_file}")
            try:
                os.remove(output_file)
            except Exception as e:
                logger.warning(f"Failed to remove {output_file}: {e}")
        existing_cards = {}
    else:
        existing_cards = load_existing_cards(output_file)
        logger.info(f"Found {len(existing_cards)} existing cards, skipping those.")

    new_count = 0
    for idx, paper in enumerate(papers):
        paper_id = paper.get("id")
        if not paper_id:
            logger.warning(f"Paper at index {idx} has no 'id', skipping.")
            continue
        if paper_id in existing_cards:
            logger.debug(f"Skipping {paper_id} ({paper.get('title', '')[:50]}...) already processed.")
            continue

        title = paper.get("title", "Unknown Title")
        abstract = paper.get("abstract", "")
        if not abstract.strip():
            logger.warning(f"Empty abstract for {paper_id}, skipping.")
            continue

        logger.info(f"[{idx+1}/{len(papers)}] Generating card for: {title[:60]}...")
        try:
            card = generate_card_with_retry(title, abstract)
            # 添加原始论文元数据
            card["id"] = paper_id
            card["published"] = paper.get("published", "")
            card["authors"] = paper.get("authors", [])
            card["pdf_url"] = paper.get("pdf_url", "")
            card["categories"] = paper.get("categories", [])
            save_card(output_file, card)
            new_count += 1
            time.sleep(REQUEST_DELAY_SEC)  # 避免限流
        except Exception as e:
            logger.error(f"Failed to generate card for {paper_id}: {e}")
            # 写入错误占位卡片，便于后续手动重试
            error_card = {
                "id": paper_id,
                "title": title,
                "problem": f"GENERATION_FAILED: {str(e)}",
                "key_idea": "ERROR",
                "method": "ERROR",
                "dataset_or_scenario": "ERROR",
                "metrics": "ERROR",
                "results_summary": "ERROR",
                "innovation_type": "other",
                "limitations": "ERROR",
                "best_fit_category": "failed",
                "confidence_level": "low",
                "published": paper.get("published", ""),
                "authors": paper.get("authors", []),
            }
            save_card(output_file, error_card)
            new_count += 1
            continue

    logger.info(f"Done. Generated {new_count} new cards. Total cards: {len(existing_cards) + new_count}")

if __name__ == "__main__":
    main()