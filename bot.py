#!/usr/bin/env python3
"""
YouTube 影片自動擷取、逐字稿分析與聯網事實求證機器人 (Master Runner)

使用方法:
  1. 處理指定播放清單:
     python3 bot.py --playlist "https://www.youtube.com/playlist?list=..."
  2. 處理單一或多個影片:
     python3 bot.py --video "https://www.youtube.com/watch?v=..."
  3. 全自動端到端認知管線 (XRay 深度分析 + 領域總結 + Subagent QC + ADHD 總結 + 發布):
     python3 bot.py --video "..." --full-pipeline
  4. 分段啟用選項:
     python3 bot.py --video "..." --domain-summary --qc --adhd-summary
"""

import os
import sys
import json
import argparse
from datetime import datetime
from typing import Dict, Any, Optional, List

from yt_fetcher import YouTubeFetcher
from yt_transcriber import YouTubeTranscriber
from fact_checker import FactChecker
from orchestrator import VideoOrchestrator

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REPORTS_DIR = os.path.join(BASE_DIR, "reports")
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")


class YouTubeFactCheckBot:
    def __init__(self, output_dir: str = DEFAULT_REPORTS_DIR,
                 model: str = "gemini-3.8-flash-high", effort: str = "high",
                 account: Optional[str] = "tool", restore_account: Optional[str] = "ai",
                 browser: Optional[str] = None, cookies_file: Optional[str] = None):
        self.output_dir = os.path.abspath(output_dir)
        self.model = model
        self.effort = effort
        self.account = account
        self.restore_account = restore_account
        self.browser = browser
        self.cookies_file = cookies_file
        self.fetcher = YouTubeFetcher(browser=browser, cookies_file=cookies_file)
        self.transcriber = YouTubeTranscriber(browser=browser, cookies_file=cookies_file)
        self.checker = FactChecker(default_model=model, default_effort=effort)
        self.history = self._load_history()
        os.makedirs(self.output_dir, exist_ok=True)

    def _load_history(self) -> Dict[str, Any]:
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {}

    def _save_history(self):
        try:
            with open(HISTORY_FILE, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️ 儲存歷史紀錄失敗: {e}", file=sys.stderr)

    @staticmethod
    def _sanitize_filename(name: str) -> str:
        safe = "".join(c for c in name if c.isalnum() or c in (' ', '_', '-', '(', ')')).strip()
        return safe[:50] or "video"

    def process_video(self, video_info: Dict[str, Any], force: bool = False) -> bool:
        vid = video_info['id']
        title = video_info['title']
        print("\n" + "=" * 65)
        print(f"🎬 處理影片: [{title}]")
        print(f"   網址: {video_info['url']} | 創作者: {video_info.get('uploader')}")
        print("=" * 65)

        if not force and vid in self.history:
            prev = self.history[vid]
            if prev.get("status") == "success" and os.path.exists(prev.get("report_path", "")):
                print(f"⏩ 該影片已於 {prev.get('processed_at')} 處理完成，跳過。")
                print(f"   報告路徑: {prev.get('report_path')}")
                return True

        # 1. 取得逐字稿
        print("📥 正在擷取影片逐字稿...")
        transcript_res = self.transcriber.fetch(vid)
        if not transcript_res or not transcript_res.get('formatted_text'):
            print(f"⚠️ 無法取得此影片的逐字稿（創作者未提供字幕或無自動字幕）。")
            self.history[vid] = {
                "title": title,
                "url": video_info['url'],
                "uploader": video_info.get('uploader'),
                "status": "no_transcript",
                "processed_at": datetime.now().isoformat()
            }
            self._save_history()
            return False

        lines_count = len(transcript_res['formatted_text'].splitlines())
        print(f"✅ 成功取得逐字稿！語言: {transcript_res['language']} | 總長度: 約 {lines_count} 行")

        # 2. 決定輸出報告路徑
        date_prefix = video_info.get('upload_date') or datetime.now().strftime("%Y%m%d")
        safe_title = self._sanitize_filename(title)
        filename = f"{date_prefix}_{safe_title}_{vid}.md"
        report_path = os.path.join(self.output_dir, filename)

        # 3. 呼叫事實查核與報告生成 (指定工作帳號執行，完成後自動復原)
        success = self.checker.run_fact_check(
            video_info=video_info,
            transcript_text=transcript_res['formatted_text'],
            output_path=report_path,
            model=self.model,
            effort=self.effort,
            exec_account=self.account,
            restore_account=self.restore_account,
            style="xray"
        )

        if success:
            self.history[vid] = {
                "title": title,
                "url": video_info['url'],
                "uploader": video_info.get('uploader'),
                "status": "success",
                "processed_at": datetime.now().isoformat(),
                "report_path": report_path
            }
            self._save_history()
            return True
        else:
            self.history[vid] = {
                "title": title,
                "url": video_info['url'],
                "uploader": video_info.get('uploader'),
                "status": "failed",
                "processed_at": datetime.now().isoformat()
            }
            self._save_history()
            return False

    def run_playlist(self, playlist_url: str, limit: int = None, force: bool = False) -> List[str]:
        print(f"🔍 正在解析播放清單: {playlist_url} ...")
        videos = self.fetcher.get_playlist_videos(playlist_url, limit=limit)
        if not videos:
            print("❌ 未在清單中找到任何影片！", file=sys.stderr)
            return []

        print(f"📋 共檢索到 {len(videos)} 部影片。開始逐一分析與事實查證...")
        urls = [v['url'] for v in videos]
        return urls


def main():
    parser = argparse.ArgumentParser(description="YouTube 影片自動擷取、XRay 認知壓縮與事實求證全流程機器人")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--playlist", help="YouTube 播放清單或頻道網址")
    group.add_argument("--video", nargs="+", help="一或多個 YouTube 影片網址或 Video ID (支援空白隔開多個網址)")

    parser.add_argument("--model", default="gemini-3.8-flash-high", help="使用的 AI 模型 (預設: gemini-3.8-flash-high)")
    parser.add_argument("--effort", default="high", help="思考/推理權重: low | medium | high | max (預設: high)")
    parser.add_argument("--account", default="tool", help="逐字稿分析時切換使用的 agy 帳號 (預設: tool)")
    parser.add_argument("--restore-account", default="ai", help="分析完成後自動切回的帳號 (預設: ai，設為 'none' 則不切換)")
    parser.add_argument("--browser", default=None, help="從指定瀏覽器提取 Cookies 以存取私人/收藏清單 (例如: edge, chrome, safari, brave)")
    parser.add_argument("--cookies", default=None, help="指定 Netscape 格式的 cookies.txt 檔案路徑")
    parser.add_argument("--output-dir", default=DEFAULT_REPORTS_DIR, help="求證報告儲存目錄 (預設: ./reports)")
    parser.add_argument("--limit", type=int, default=None, help="最多處理的影片數量")
    parser.add_argument("--force", action="store_true", help="強制重新處理即使歷史紀錄已存在")

    # 全流程編排選項
    parser.add_argument("--full-pipeline", action="store_true", help="執行全自動端到端管線 (XRay 深度分析 + 領域總結 + Subagent QC + ADHD 總結 + 雲端發布)")
    parser.add_argument("--xray", action="store_true", default=True, help="使用 XRay 認知壓縮與架構師深度技術拆解 (預設: True)")
    parser.add_argument("--domain-summary", action="store_true", help="自動產出分領域深度總結 (Domain Summaries)")
    parser.add_argument("--qc", action="store_true", help="啟動 Subagent QC 品質保證抽查 (嚴格限制單代理 <= 2 篇)")
    parser.add_argument("--adhd-summary", action="store_true", help="產出 Top-6 必讀清單與 ADHD 風格【今天我一定要知道的五件事】")
    parser.add_argument("--publish", action="store_true", help="執行雲端發布至 Vercel (jamisliao@gmail.com) 與 Cloudflare R2 (jamisliao.tool@gmail.com)")
    parser.add_argument("--vercel-account", default="jamisliao@gmail.com", help="Vercel 部署帳號 (預設: jamisliao@gmail.com)")
    parser.add_argument("--cf-account", default="jamisliao.tool@gmail.com", help="Cloudflare R2 帳號 (預設: jamisliao.tool@gmail.com)")

    args = parser.parse_args()

    restore_acc = None if args.restore_account.lower() == "none" else args.restore_account
    exec_acc = None if args.account.lower() == "none" else args.account

    # 取得影片 URL 清單
    video_urls = []
    if args.video:
        video_urls = args.video
    elif args.playlist:
        fetcher = YouTubeFetcher(browser=args.browser, cookies_file=args.cookies)
        videos = fetcher.get_playlist_videos(args.playlist, limit=args.limit)
        video_urls = [v['url'] for v in videos]

    if not video_urls:
        print("❌ 未取得任何待處理影片網址！", file=sys.stderr)
        sys.exit(1)

    # 判斷是否需要啟用全流程編排管線
    use_orchestrator = args.full_pipeline or args.domain_summary or args.qc or args.adhd_summary or args.publish

    if use_orchestrator:
        orchestrator = VideoOrchestrator(
            output_dir=args.output_dir,
            model=args.model,
            effort=args.effort,
            account=exec_acc,
            restore_account=restore_acc,
            browser=args.browser,
            cookies_file=args.cookies,
            vercel_account=args.vercel_account,
            cf_account=args.cf_account
        )

        run_domains = args.full_pipeline or args.domain_summary
        run_qc = args.full_pipeline or args.qc
        run_adhd = args.full_pipeline or args.adhd_summary
        do_publish = args.full_pipeline or args.publish

        res = orchestrator.run_pipeline(
            video_urls=video_urls,
            force=args.force,
            run_domains=run_domains,
            run_qc=run_qc,
            run_adhd=run_adhd,
            publish=do_publish
        )

        sys.exit(0 if res.get("reports") else 1)
    else:
        # 單純逐部處理
        bot = YouTubeFactCheckBot(
            output_dir=args.output_dir,
            model=args.model,
            effort=args.effort,
            account=exec_acc,
            restore_account=restore_acc,
            browser=args.browser,
            cookies_file=args.cookies
        )
        total = len(video_urls)
        print(f"📋 共收到 {total} 部影片分析請求。開始逐一處理...")
        success_count = 0
        for idx, v_url in enumerate(video_urls, 1):
            print(f"\n[進度: {idx}/{total}] 正在檢索影片資訊: {v_url}")
            vinfo = bot.fetcher.get_single_video_info(v_url)
            if not vinfo:
                print(f"❌ 無法解析該影片網址: {v_url}", file=sys.stderr)
                continue
            if bot.process_video(vinfo, force=args.force):
                success_count += 1

        print("\n" + "=" * 65)
        print(f"🏁 批次影片處理完成！成功產出 {success_count}/{total} 份求證報告。")
        print(f"📁 報告儲存目錄: {bot.output_dir}")
        print("=" * 65)
        sys.exit(0 if success_count > 0 else 1)


if __name__ == "__main__":
    main()
