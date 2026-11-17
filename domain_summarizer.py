#!/usr/bin/env python3
"""
領域深度總結生成模組 (Domain Summaries Generator)
依據 XRay 分析報告的領域標籤進行自動歸類，並使用 gemini-3.8-flash-high 生成符合
Obsidian 與 HTML 生成腳本嚴格格式規範的「領域總結」Markdown 檔案。

⚠️ 格式規範硬性要求 (相容 validate_domain_summaries.py 與 HTML 閱讀器):
1. 必須包含 `## 總結概述` (200~300 字深度總結)
2. 必須包含 `## 核心洞察與共同趨勢`
3. 核心洞察中的每一點，必須且只能使用三級標題 `### ` 開頭！(禁止無序列表)
4. 必須包含 `## 行動建議與實踐指南 (Actionable Takeaways)`
"""

import os
import re
import sys
import glob
import subprocess
from datetime import datetime
from typing import List, Dict, Any, Optional

from account_manager import AccountManager


class DomainSummarizer:
    def __init__(self, model: str = "gemini-3.8-flash-high", effort: str = "high"):
        self.model = model
        self.effort = effort
        self.mgr = AccountManager()

    @staticmethod
    def extract_metadata_from_report(file_path: str) -> Dict[str, Any]:
        """從報告檔案解析 YAML Frontmatter 及核心內容"""
        meta = {
            "file_path": file_path,
            "filename": os.path.basename(file_path),
            "title": os.path.basename(file_path).replace(".md", ""),
            "domain": "AI工程",
            "tags": [],
            "source_url": "",
            "summary": "",
            "content": ""
        }
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            meta["content"] = content

            # 解析 YAML frontmatter
            yaml_match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
            if yaml_match:
                yaml_text = yaml_match.group(1)
                for line in yaml_text.splitlines():
                    if line.startswith("domain:"):
                        meta["domain"] = line.split(":", 1)[1].strip().strip('"\'')
                    elif line.startswith("source_url:"):
                        meta["source_url"] = line.split(":", 1)[1].strip().strip('"\'')
                    elif line.startswith("original_title:"):
                        meta["title"] = line.split(":", 1)[1].strip().strip('"\'')
                    elif line.startswith("tags:"):
                        tags_str = line.split(":", 1)[1].strip()
                        tags_str = tags_str.strip("[]")
                        meta["tags"] = [t.strip().strip('"\'') for t in tags_str.split(",") if t.strip()]

            # 若無明確 domain 或為通用預設，從標題與前段內容智慧推斷
            if not meta.get("domain") or meta["domain"] in ("None", "AI工程"):
                lower_content = (meta["title"] + " " + content[:2500]).lower()
                if any(k in lower_content for k in ["agent", "代理", "sdlc", "multi-agent", "全端開發教程"]):
                    meta["domain"] = "Agent架構"
                elif any(k in lower_content for k in ["企業", "導入", "公司", "商業", "組織", "卡關", "ep466"]):
                    meta["domain"] = "商業策略"
                elif any(k in lower_content for k in ["spacex", "火箭", "硬體", "晶片", "lauren tan"]):
                    meta["domain"] = "前沿技術"
                elif any(k in lower_content for k in ["meta", "alexandr wang", "論文", "研究", "評估", "benchmark"]):
                    meta["domain"] = "AI研究"
                elif any(k in lower_content for k in ["grok", "cursor", "工具", "bot", "教學"]):
                    meta["domain"] = "AI工具"
                elif any(k in lower_content for k in ["factory", "架構", "系統", "分佈式", "分散式"]):
                    meta["domain"] = "系統架構"

            # 抓取餐巾紙一句話或執行摘要
            summary_match = re.search(r"## NAPKIN \| 餐巾紙.*?### 一句話\s*\n>\s*(.*?)(?=\n\n|\n###|\n##)", content, re.DOTALL)
            if summary_match:
                meta["summary"] = summary_match.group(1).strip()
            else:
                exec_match = re.search(r"### 1\. 執行摘要.*?\n(.*?)(?=\n---|\n###|\n##)", content, re.DOTALL)
                if exec_match:
                    meta["summary"] = exec_match.group(1).strip()

        except Exception as e:
            print(f"⚠️ 解析檔案 {file_path} 失敗: {e}", file=sys.stderr)

        return meta

    def group_by_domain(self, report_paths: List[str]) -> Dict[str, List[Dict[str, Any]]]:
        """將多份報告按領域分類"""
        domains: Dict[str, List[Dict[str, Any]]] = {}
        for p in report_paths:
            if not os.path.exists(p) or not p.endswith(".md"):
                continue
            # 跳過領域總結自身
            if "領域總結" in p or "ADHD" in p or "QC_AUDIT" in p:
                continue
            meta = self.extract_metadata_from_report(p)
            d = meta["domain"]
            if d not in domains:
                domains[d] = []
            domains[d].append(meta)
        return domains

    def build_domain_summary_prompt(self, domain: str, articles: List[Dict[str, Any]], date_str: str) -> str:
        """構建嚴格符合格式規範的領域總結 Prompt"""
        articles_context = []
        for idx, art in enumerate(articles, 1):
            snippet = art['content'][:3000] # 前 3000 字包含核心骨架與精讀
            articles_context.append(
                f"### 【參考文章 {idx}】：{art['title']}\n"
                f"- 原始來源/連結：{art['source_url']}\n"
                f"- 核心內容摘錄：\n{snippet}\n"
            )
        all_context = "\n---\n".join(articles_context)

        return f"""
你是一位擁有 30 年經驗的首席軟體架構師 (Principal Software Architect)。
請根據以下在【{domain}】領域下的 {len(articles)} 篇 YouTube 影片 XRay 深度分析報告，撰寫一份「高密度、深入且具體」的 Markdown 格式「領域總結」。

【重要格式與品質要求】：
1. 全篇嚴格使用繁體中文（Traditional Chinese），台灣技術用語。
2. 拒絕浮於表面的空泛流水帳，必須保留核心技術名詞、架構決策原因與具體案例。
3. ⚠️【最高嚴重警告】：在「## 核心洞察與共同趨勢」區塊內，每一點核心洞察都「必須且只能使用三級標題 `### ` 開頭」（例如 `### 1. [核心洞察標題]`），絕對禁止使用無序列表（* 或 -）作為洞察標題，否則會導致 HTML 解析器渲染失敗！

輸出格式必須嚴格如下，絕不可增減一級或二級標題：

# 領域總結：{domain} ({date_str})

## 總結概述
(撰寫約 200-300 字的深度總結，涵蓋核心技術、產業演進或架構重塑的脈絡，展現首席架構師的洞見。)

## 核心洞察與共同趨勢
### 1. [核心洞察標題]
[針對此洞察的詳細背景、根本原理與架構權衡說明]
* **[{articles[0]['title']}]**：[具體的解法、技術細節或架構決策]

### 2. [核心洞察標題]
[詳細說明...]
(根據內容列出 3-5 點重要洞察，每點都必須嚴格使用 `### ` 開頭)

## 行動建議與實踐指南 (Actionable Takeaways)
1. **[具體行動一]**：[詳細說明工程團隊該如何落地實踐，例如採用什麼架構模式或規範]
2. **[具體行動二]**：[詳細說明...]

---
【輸入的 XRay 深度拆解內容】：
{all_context}
"""

    def generate_summary(self, domain: str, articles: List[Dict[str, Any]],
                         output_dir: str, date_str: Optional[str] = None) -> Optional[str]:
        """為指定領域生成一份領域總結並寫入目標目錄"""
        if not date_str:
            date_str = datetime.now().strftime("%Y%m%d")

        output_filename = f"{date_str}_{domain}_領域總結.md"
        output_path = os.path.join(output_dir, output_filename)
        os.makedirs(output_dir, exist_ok=True)

        print(f"📊 正在生成【{domain}】領域總結 (涵蓋 {len(articles)} 篇影片分析)...")
        prompt = self.build_domain_summary_prompt(domain, articles, date_str)

        cmd = [
            "agy",
            "-p", prompt,
            "--model", self.model,
            "--mode", "auto",
            "--dangerously-skip-permissions"
        ]
        if self.effort:
            cmd.extend(["--effort", self.effort])

        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            stdout = proc.stdout.strip()
            stderr = proc.stderr.strip()

            if proc.returncode == 0 and len(stdout) > 200:
                # 簡單清理可能的代碼塊包裹
                content = stdout
                if content.startswith("```markdown"):
                    content = content[len("```markdown"):].strip()
                if content.startswith("```"):
                    content = content[3:].strip()
                if content.endswith("```"):
                    content = content[:-3].strip()

                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"✅ 【{domain}】領域總結生成成功！路徑: {output_path}")
                return output_path
            else:
                print(f"❌ 生成領域總結失敗: {stderr[:300]}", file=sys.stderr)
        except Exception as e:
            print(f"❌ 呼叫 agy 失敗: {e}", file=sys.stderr)

        return None

    def run_all(self, report_paths: List[str], output_dir: str,
                date_str: Optional[str] = None) -> List[str]:
        """批次處理所有報告，自動按領域聚合並產出所有領域總結"""
        grouped = self.group_by_domain(report_paths)
        print(f"📂 報告按領域分組完成，共偵測到 {len(grouped)} 個領域: {list(grouped.keys())}")

        generated_files = []
        for domain, articles in grouped.items():
            out_file = self.generate_summary(domain, articles, output_dir, date_str=date_str)
            if out_file:
                generated_files.append(out_file)

        return generated_files


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 domain_summarizer.py <report1.md> [report2.md ...]")
        sys.exit(1)
    summarizer = DomainSummarizer()
    reports = sys.argv[1:]
    out_dir = os.path.join(os.path.dirname(os.path.abspath(reports[0])), "領域總結")
    res = summarizer.run_all(reports, output_dir=out_dir)
    print(f"🎉 產出 {len(res)} 份領域總結。")
