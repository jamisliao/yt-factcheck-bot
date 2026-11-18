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
import getpass
import argparse
from datetime import datetime
from typing import Dict, Any, Optional, List

from yt_fetcher import YouTubeFetcher, YouTubeKeychainStore, YouTubeDataAPIClient
from yt_transcriber import YouTubeTranscriber
from fact_checker import FactChecker
from orchestrator import VideoOrchestrator

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REPORTS_DIR = os.path.join(BASE_DIR, "reports")
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")
PLAYLISTS_CONFIG_FILE = os.path.join(BASE_DIR, "playlists.json")


class YouTubeFactCheckBot:
    def __init__(self, output_dir: str = DEFAULT_REPORTS_DIR,
                 model: str = "gemini-3.8-flash-high", effort: str = "high",
                 account: Optional[str] = "tool", restore_account: Optional[str] = "ai",
                 api_key: Optional[str] = None,
                 browser: Optional[str] = None, cookies_file: Optional[str] = None):
        self.output_dir = os.path.abspath(output_dir)
        self.model = model
        self.effort = effort
        self.account = account
        self.restore_account = restore_account
        self.api_key = api_key
        self.browser = browser
        self.cookies_file = cookies_file
        self.fetcher = YouTubeFetcher(api_key=api_key, browser=browser, cookies_file=cookies_file)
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


def load_saved_playlists() -> List[Dict[str, str]]:
    if os.path.exists(PLAYLISTS_CONFIG_FILE):
        try:
            with open(PLAYLISTS_CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return []


def save_playlists_config(playlists: List[Dict[str, str]]):
    with open(PLAYLISTS_CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(playlists, f, ensure_ascii=False, indent=2)


def main():
    parser = argparse.ArgumentParser(description="YouTube 影片自動擷取、XRay 認知壓縮與事實求證全流程機器人")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--playlist", help="YouTube 播放清單網址、ID 或簡寫 (WL=稍後觀看, LL=喜歡的影片)")
    group.add_argument("--video", nargs="+", help="一或多個 YouTube 影片網址或 Video ID (支援空白隔開多個網址)")
    group.add_argument("--discover-playlists", action="store_true", help="列出帳號下所有的收藏播放清單 (需搭配 --browser edge 或 --cookies)")
    group.add_argument("--add-playlist", help="將常用的收藏清單加入自動追蹤設定 (playlists.json)")
    group.add_argument("--sync", action="store_true", help="自動掃描所有已註冊的收藏清單，僅針對『新增未處理』的影片執行分析")
    group.add_argument("--set-api-key", action="store_true", help="安全地將 YouTube Data API v3 Key 加密存入 macOS Keychain (無明文殘留)")
    group.add_argument("--check-api-key", action="store_true", help="測試 macOS Keychain 中的 YouTube API Key 是否有效 (不印出金鑰)")
    group.add_argument("--delete-api-key", action="store_true", help="從 macOS Keychain 移除已儲存的 YouTube API Key")

    parser.add_argument("--playlist-name", default="預設收藏清單", help="搭配 --add-playlist 使用的清單名稱")
    parser.add_argument("--model", default="gemini-3.8-flash-high", help="使用的 AI 模型 (預設: gemini-3.8-flash-high)")
    parser.add_argument("--effort", default="high", help="思考/推理權重: low | medium | high | max (預設: high)")
    parser.add_argument("--account", default="tool", help="逐字稿分析時切換使用的 agy 帳號 (預設: tool)")
    parser.add_argument("--restore-account", default="ai", help="分析完成後自動切回的帳號 (預設: ai，設為 'none' 則不切換)")
    parser.add_argument("--api-key", default=None, help="Google YouTube Data API v3 專用金鑰 (亦可設定環境變數 YOUTUBE_API_KEY)")
    parser.add_argument("--browser", default=None, help="從指定瀏覽器提取 Cookies 以存取私人/收藏清單 (例如: edge, edge:Profile 1, chrome)")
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

    # 0. Keychain API Key 安全管理
    if args.set_api_key:
        print("🔐 【YouTube Data API v3 Key 安全寫入精靈】")
        print("   輸入過程為隱藏模式（不會顯示字元，也不會留存在終端機歷史紀錄中）。")
        raw_key = getpass.getpass("👉 請貼上您的 Google API Key 並按 Enter: ").strip()
        if not raw_key:
            print("❌ 未輸入任何金鑰，已取消操作。", file=sys.stderr)
            sys.exit(1)
        print("🧪 正在進行 1-unit 輕量連線驗證 (查詢公開影片資訊)...")
        try:
            test_client = YouTubeDataAPIClient(raw_key)
            test_res = test_client.get_single_video("jNQXAC9IVRw")
            if not test_res:
                print("❌ API Key 驗證失敗！請確認在 Google Cloud Console 已啟用「YouTube Data API v3」且金鑰未填錯。", file=sys.stderr)
                sys.exit(1)
            print(f"✅ Google API 連線測試通過！(測試回應影片: {test_res['title']})")
        except Exception as e:
            print(f"❌ API Key 連線測試異常: {e}", file=sys.stderr)
            sys.exit(1)

        if YouTubeKeychainStore.save_key(raw_key):
            print("🎉 成功！您的 YouTube API Key 已加密寫入 macOS Keychain（本機零明文殘留）。")
            print("   之後執行 --sync 或 --playlist 時將自動安全載入，無需再傳 --api-key。")
            sys.exit(0)
        else:
            sys.exit(1)

    if args.check_api_key:
        kc_key = YouTubeKeychainStore.get_key()
        if not kc_key:
            print("⚠️ macOS Keychain 中尚未設定 YouTube API Key。請執行: python3 bot.py --set-api-key")
            sys.exit(1)
        print("🔐 偵測到 macOS Keychain 已存有加密金鑰，正在測試連線...")
        try:
            test_client = YouTubeDataAPIClient(kc_key)
            test_res = test_client.get_single_video("jNQXAC9IVRw")
            if test_res:
                print(f"✅ 驗證通過！YouTube Data API v3 狀態正常 (測試回應: {test_res['title']})。")
                sys.exit(0)
            else:
                print("❌ 金鑰存在但 API 呼叫失敗，請檢查 GCP 權限或配額狀態。", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"❌ 測試過程發生錯誤: {e}", file=sys.stderr)
            sys.exit(1)

    if args.delete_api_key:
        if YouTubeKeychainStore.delete_key():
            print("🗑️ 已從 macOS Keychain 徹底移除 YouTube API Key。")
            sys.exit(0)
        else:
            print("ℹ️ Keychain 中找不到該金鑰紀錄或已完成清除。")
            sys.exit(0)

    # 1. 探索帳號下所有播放清單
    if args.discover_playlists:
        fetcher = YouTubeFetcher(api_key=args.api_key, browser=args.browser, cookies_file=args.cookies)
        pls = fetcher.discover_user_playlists()
        print(f"📋 帳號下的播放清單 (共 {len(pls)} 個):")
        for idx, p in enumerate(pls, 1):
            print(f"  {idx}. [{p['id']}] {p['title']} -> {p['url']}")
        sys.exit(0)

    # 2. 新增追蹤清單至 playlists.json
    if args.add_playlist:
        saved = load_saved_playlists()
        resolved_url = YouTubeFetcher.resolve_playlist_shortcut(args.add_playlist)
        if not any(item["url"] == resolved_url for item in saved):
            saved.append({"name": args.playlist_name, "url": resolved_url})
            save_playlists_config(saved)
            print(f"✅ 已將播放清單【{args.playlist_name}】({resolved_url}) 加入自動追蹤清單 ({PLAYLISTS_CONFIG_FILE})！")
        else:
            print(f"ℹ️ 該播放清單已存在於追蹤清單中: {resolved_url}")
        sys.exit(0)

    # 3. 取得影片 URL 清單
    video_urls = []
    if args.video:
        video_urls = args.video
    elif args.playlist:
        fetcher = YouTubeFetcher(api_key=args.api_key, browser=args.browser, cookies_file=args.cookies)
        videos = fetcher.get_playlist_videos(args.playlist, limit=args.limit)
        video_urls = [v['url'] for v in videos]
    elif args.sync:
        saved = load_saved_playlists()
        if not saved:
            print("⚠️ 尚未設定任何追蹤清單！請先執行 `--add-playlist <網址或WL/LL>` 新增。", file=sys.stderr)
            sys.exit(1)
        fetcher = YouTubeFetcher(api_key=args.api_key, browser=args.browser, cookies_file=args.cookies)
        history = {}
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    history = json.load(f)
            except Exception:
                pass
        for item in saved:
            print(f"🔄 正在同步清單【{item['name']}】({item['url']})...")
            videos = fetcher.get_playlist_videos(item['url'], limit=args.limit)
            new_vids = [v for v in videos if args.force or v['id'] not in history or history[v['id']].get('status') != 'success']
            print(f"   共檢索到 {len(videos)} 部影片，其中 {len(new_vids)} 部為尚未處理的新影片。")
            video_urls.extend([v['url'] for v in new_vids])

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
            api_key=args.api_key,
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
            api_key=args.api_key,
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
