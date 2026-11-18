#!/usr/bin/env python3
"""
YouTube 影片與播放清單擷取模組 (YouTube Fetcher)
支援:
  1. 官方標準 Google YouTube Data API v3 (使用 API Key)
  2. yt-dlp 原生提取 (無 API Key 時作為通用回退方案，或讀取瀏覽器 Cookies)
"""

import os
import sys
import re
import subprocess
from typing import List, Dict, Any, Optional

KEYCHAIN_YT_SERVICE = "yt-factcheck-bot-youtube-api"
KEYCHAIN_YT_ACCOUNT = "youtube_data_api_v3_key"


class YouTubeKeychainStore:
    """macOS 原生 Keychain 安全金鑰儲存器 (全程加密存放，零明文落磁碟、不進指令列參數)"""

    @staticmethod
    def save_key(api_key: str) -> bool:
        api_key = api_key.strip()
        if not api_key or not re.match(r'^[A-Za-z0-9_-]{20,120}$', api_key):
            print("❌ API Key 格式異常（應僅包含英數字、底線與連字號）。", file=sys.stderr)
            return False
        try:
            # 透過 stdin 傳遞給 security -i，避免金鑰出現在 ps 程序參數中
            stdin_cmd = f'add-generic-password -U -s "{KEYCHAIN_YT_SERVICE}" -a "{KEYCHAIN_YT_ACCOUNT}" -w "{api_key}"\n'
            res = subprocess.run(["security", "-i"], input=stdin_cmd, capture_output=True, text=True)
            return res.returncode == 0
        except Exception as e:
            print(f"❌ 寫入 macOS Keychain 失敗: {e}", file=sys.stderr)
            return False

    @staticmethod
    def get_key() -> Optional[str]:
        try:
            res = subprocess.run(
                ["security", "find-generic-password", "-s", KEYCHAIN_YT_SERVICE, "-a", KEYCHAIN_YT_ACCOUNT, "-w"],
                capture_output=True,
                text=True
            )
            if res.returncode == 0:
                val = res.stdout.strip()
                return val if val else None
        except Exception:
            pass
        return None

    @staticmethod
    def delete_key() -> bool:
        try:
            res = subprocess.run(
                ["security", "delete-generic-password", "-s", KEYCHAIN_YT_SERVICE, "-a", KEYCHAIN_YT_ACCOUNT],
                capture_output=True,
                text=True
            )
            return res.returncode == 0
        except Exception:
            return False

try:
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    HAS_GOOGLE_API = True
except ImportError:
    HAS_GOOGLE_API = False

import yt_dlp


def parse_iso8601_duration(duration_str: str) -> int:
    """解析 YouTube API 返回的 ISO 8601 時長格式 (例: PT1H2M3S -> 3723 秒)"""
    if not duration_str:
        return 0
    match = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', duration_str)
    if not match:
        return 0
    days, hours, minutes, seconds = [int(x or 0) for x in match.groups()]
    return days * 86400 + hours * 3600 + minutes * 60 + seconds


class YouTubeDataAPIClient:
    """使用官方 Google YouTube Data API v3 進行標準化資料擷取"""
    def __init__(self, api_key: str):
        if not HAS_GOOGLE_API:
            raise ImportError("未安裝 google-api-python-client，請先執行 pip install google-api-python-client")
        self.api_key = api_key.strip()
        self.service = self._build_service()

    def _build_service(self):
        """建立全新的 YouTube Data API 服務實例 (防止 httplib2 長時間閒置導致 BrokenPipeError)"""
        return build('youtube', 'v3', developerKey=self.api_key, cache_discovery=False)

    def get_single_video(self, video_id: str) -> Optional[Dict[str, Any]]:
        """透過官方 API 取得單一影片中繼資料 (內建斷線重建重試機制)"""
        for attempt in range(2):
            try:
                req = self.service.videos().list(part="snippet,contentDetails", id=video_id)
                resp = req.execute(num_retries=2)
                items = resp.get("items", [])
                if not items:
                    return None
                item = items[0]
                snippet = item.get("snippet", {})
                content_details = item.get("contentDetails", {})
                iso_dur = content_details.get("duration", "")
                dur_sec = parse_iso8601_duration(iso_dur)
                return {
                    'id': video_id,
                    'title': snippet.get("title", "Unknown Title"),
                    'url': f"https://www.youtube.com/watch?v={video_id}",
                    'uploader': snippet.get("channelTitle", "Unknown Uploader"),
                    'duration': dur_sec,
                    'upload_date': snippet.get("publishedAt", "")[:10].replace("-", ""),
                    'description': (snippet.get("description") or "")[:500]
                }
            except (BrokenPipeError, ConnectionError, OSError) as e:
                if attempt == 0:
                    print(f"🔄 [Google API] 偵測到閒置連線中斷 ({e})，自動重建連線重試...", file=sys.stderr)
                    self.service = self._build_service()
                    continue
                print(f"⚠️ [YouTube Data API 連線錯誤] 查詢影片 ({video_id}) 失敗: {e}", file=sys.stderr)
                return None
            except HttpError as e:
                print(f"⚠️ [YouTube Data API 錯誤] 查詢影片 ({video_id}) 失敗: {e}", file=sys.stderr)
                return None
            except Exception as e:
                print(f"⚠️ [YouTube Data API 例外] 查詢影片 ({video_id}) 失敗: {e}", file=sys.stderr)
                return None
        return None

    def get_playlist_videos(self, playlist_id: str, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        透過官方 API 取得播放清單中所有影片資料
        (支援多頁分頁、批次查詢時長與閒置連線重建)
        """
        for attempt in range(2):
            videos = []
            next_page_token = None
            try:
                while True:
                    max_results = min(50, limit - len(videos)) if limit else 50
                    req = self.service.playlistItems().list(
                        part="snippet,contentDetails",
                        playlistId=playlist_id,
                        maxResults=max_results,
                        pageToken=next_page_token
                    )
                    resp = req.execute(num_retries=2)
                    items = resp.get("items", [])
                    for item in items:
                        snippet = item.get("snippet", {})
                        content_details = item.get("contentDetails", {})
                        vid = content_details.get("videoId") or snippet.get("resourceId", {}).get("videoId")
                        if not vid:
                            continue
                        # 排除已下架或私有影片
                        title = snippet.get("title", "Unknown Title")
                        if title in ("Private video", "Deleted video"):
                            continue
                        videos.append({
                            'id': vid,
                            'title': title,
                            'url': f"https://www.youtube.com/watch?v={vid}",
                            'uploader': snippet.get("videoOwnerChannelTitle") or snippet.get("channelTitle", "Unknown Uploader"),
                            'duration': 0,
                            'upload_date': snippet.get("publishedAt", "")[:10].replace("-", ""),
                            'description': (snippet.get("description") or "")[:300]
                        })
                        if limit and len(videos) >= limit:
                            break

                    next_page_token = resp.get("nextPageToken")
                    if not next_page_token or (limit and len(videos) >= limit):
                        break

                # 批次補足時長資訊 (每次最多 50 筆)
                if videos:
                    for i in range(0, len(videos), 50):
                        batch = videos[i:i + 50]
                        vids = [v['id'] for v in batch]
                        v_req = self.service.videos().list(part="contentDetails", id=",".join(vids))
                        v_resp = v_req.execute(num_retries=2)
                        dur_map = {}
                        for v_item in v_resp.get("items", []):
                            iso_dur = v_item.get("contentDetails", {}).get("duration", "")
                            dur_map[v_item["id"]] = parse_iso8601_duration(iso_dur)
                        for v in batch:
                            if v['id'] in dur_map:
                                v['duration'] = dur_map[v['id']]
                return videos
            except (BrokenPipeError, ConnectionError, OSError) as e:
                if attempt == 0:
                    print(f"🔄 [Google API] 清單連線中斷 ({e})，自動重建連線重試...", file=sys.stderr)
                    self.service = self._build_service()
                    continue
                print(f"⚠️ [YouTube Data API 連線錯誤] 查詢清單失敗: {e}", file=sys.stderr)
                return []
            except HttpError as e:
                if e.resp.status in (403, 404):
                    print(f"\n⚠️ [YouTube Data API 存取受限] 清單 ID [{playlist_id}] 無法存取。\n"
                          f"   原因: 該清單目前設定為『私人 (Private)』或不存在。\n"
                          f"   💡 解決方案: 使用 Google API Key 存取時，請在 YouTube 網頁將該收藏清單隱私設定由『私人』改為『不公開 (Unlisted)』！\n"
                          f"   （改為不公開後，清單不會出現在公開頻道與搜尋中，唯有持有 API Key / 連結者能正常存取。）\n",
                          file=sys.stderr)
                else:
                    print(f"⚠️ [YouTube Data API 錯誤] 查詢清單失敗: {e}", file=sys.stderr)
                return []
            except Exception as e:
                print(f"⚠️ [YouTube Data API 例外] 查詢清單失敗: {e}", file=sys.stderr)
                return []

        return []


class YouTubeFetcher:
    def __init__(self, api_key: Optional[str] = None, browser: Optional[str] = None, cookies_file: Optional[str] = None):
        key_source = None
        if api_key:
            self.api_key = api_key
            key_source = "CLI 參數"
        else:
            kc_key = YouTubeKeychainStore.get_key()
            if kc_key:
                self.api_key = kc_key
                key_source = "macOS Keychain (加密儲存)"
            else:
                env_key = os.environ.get("YOUTUBE_API_KEY") or os.environ.get("GOOGLE_API_KEY")
                self.api_key = env_key
                if env_key:
                    key_source = "環境變數"

        self.key_source = key_source
        self.browser = browser
        self.cookies_file = cookies_file
        self.api_client: Optional[YouTubeDataAPIClient] = None

        if self.api_key and HAS_GOOGLE_API:
            try:
                self.api_client = YouTubeDataAPIClient(self.api_key)
                if key_source == "macOS Keychain (加密儲存)":
                    print("🔐 [安全驗證] 已自動從 macOS Keychain 載入加密 YouTube Data API v3 金鑰。")
            except Exception as e:
                print(f"⚠️ 初始化 Google YouTube API 失敗: {e}", file=sys.stderr)

        self.ydl_opts = {
            'extract_flat': True,
            'skip_download': True,
            'quiet': True,
            'no_warnings': True,
        }
        if cookies_file and os.path.exists(cookies_file):
            self.ydl_opts['cookiefile'] = os.path.abspath(cookies_file)
        elif browser:
            if ":" in browser:
                b_name, b_profile = browser.split(":", 1)
                self.ydl_opts['cookiesfrombrowser'] = (b_name.lower().strip(), b_profile.strip(), None, None)
            else:
                self.ydl_opts['cookiesfrombrowser'] = (browser.lower().strip(),)

    @staticmethod
    def resolve_playlist_shortcut(playlist_url_or_key: str) -> str:
        """支援常用收藏清單簡寫 (WL=稍後觀看, LL=喜歡的影片, playlists=所有清單)"""
        key = playlist_url_or_key.strip()
        shortcuts = {
            "WL": "https://www.youtube.com/playlist?list=WL",
            "watch_later": "https://www.youtube.com/playlist?list=WL",
            "稍後觀看": "https://www.youtube.com/playlist?list=WL",
            "LL": "https://www.youtube.com/playlist?list=LL",
            "liked": "https://www.youtube.com/playlist?list=LL",
            "喜歡的影片": "https://www.youtube.com/playlist?list=LL",
            "playlists": "https://www.youtube.com/feed/playlists",
        }
        if key in shortcuts:
            return shortcuts[key]
        if re.match(r'^(PL|UU|FL|RD|OL|WL|LL)[0-9A-Za-z_-]+$', key):
            return f"https://www.youtube.com/playlist?list={key}"
        return key

    @staticmethod
    def extract_playlist_id(url_or_key: str) -> Optional[str]:
        """從 URL 或字串萃取 Playlist ID (例如: list=PLxxxxxx)"""
        url_or_key = url_or_key.strip()
        m = re.search(r'[?&]list=([0-9A-Za-z_-]+)', url_or_key)
        if m:
            return m.group(1)
        if re.match(r'^(PL|UU|FL|RD|OL|WL|LL)[0-9A-Za-z_-]+$', url_or_key):
            return url_or_key
        return None

    @staticmethod
    def extract_video_id(url_or_id: str) -> Optional[str]:
        """從各種格式的 YouTube URL 或 ID 萃取標準 video_id"""
        url_or_id = url_or_id.strip()
        if len(url_or_id) == 11 and re.match(r'^[a-zA-Z0-9_-]{11}$', url_or_id):
            return url_or_id
        
        patterns = [
            r'(?:v=|\/)([0-9A-Za-z_-]{11}).*',
            r'youtu\.be\/([0-9A-Za-z_-]{11})',
            r'youtube\.com\/shorts\/([0-9A-Za-z_-]{11})'
        ]
        for p in patterns:
            match = re.search(p, url_or_id)
            if match:
                return match.group(1)
        return None

    def get_single_video_info(self, url_or_id: str) -> Optional[Dict[str, Any]]:
        """取得單一影片的詳細資訊 (優先使用 Google API Key，其次 fallback 至 yt-dlp)"""
        vid = self.extract_video_id(url_or_id)

        # 1. 優先使用官方 Google API
        if self.api_client and vid:
            info = self.api_client.get_single_video(vid)
            if info:
                return info

        # 2. 回退至 yt-dlp
        target_url = f"https://www.youtube.com/watch?v={vid}" if vid else url_or_id
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(target_url, download=False)
                if not info:
                    return None
                return {
                    'id': info.get('id', vid or ''),
                    'title': info.get('title', 'Unknown Title'),
                    'url': f"https://www.youtube.com/watch?v={info.get('id', vid)}",
                    'uploader': info.get('uploader') or info.get('channel', 'Unknown Uploader'),
                    'duration': info.get('duration', 0),
                    'upload_date': info.get('upload_date', ''),
                    'description': info.get('description', '')[:500]
                }
        except Exception as e:
            print(f"⚠️ 取得影片資訊失敗 ({url_or_id}): {e}", file=sys.stderr)
            return None

    def get_playlist_videos(self, playlist_url: str, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        取得播放清單中的所有影片基本資料
        優先策略: 若配置了 Google API Key 且為標準清單 ID，優先透過官方 API 抓取
        """
        playlist_url = self.resolve_playlist_shortcut(playlist_url)
        pid = self.extract_playlist_id(playlist_url)

        # 1. 優先使用官方 Google YouTube Data API v3
        if self.api_client and pid:
            print(f"🌐 [Google API] 正在透過官方 YouTube Data API v3 擷取清單資料 (ID: {pid})...")
            videos = self.api_client.get_playlist_videos(pid, limit=limit)
            if videos:
                return videos
            print("ℹ️ Google API 未取得資料或受限，嘗試以備用方案解析...")

        # 2. 回退至 yt-dlp 原生提取
        videos = []
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(playlist_url, download=False)
                if not info:
                    return []
                
                # 若傳入的是單部影片而非清單
                if 'entries' not in info:
                    single = self.get_single_video_info(playlist_url)
                    return [single] if single else []

                entries = info.get('entries') or []
                for entry in entries:
                    if not entry:
                        continue
                    vid = entry.get('id')
                    if not vid:
                        continue
                    videos.append({
                        'id': vid,
                        'title': entry.get('title', 'Unknown Title'),
                        'url': f"https://www.youtube.com/watch?v={vid}",
                        'uploader': entry.get('uploader') or entry.get('channel', 'Unknown Uploader'),
                        'duration': entry.get('duration', 0),
                        'upload_date': entry.get('upload_date', ''),
                        'description': (entry.get('description') or '')[:300]
                    })
                    if limit and len(videos) >= limit:
                        break
        except Exception as e:
            err_msg = str(e)
            if "could not find" in err_msg and "cookies database" in err_msg:
                print(f"⚠️ [Cookie 權限提醒] 無法直接讀取 {self.browser} 的 Cookie 資料庫。\n"
                      f"   解法: 建議使用 Google API Key 搭配『不公開』清單，免 Cookie 最穩定！\n"
                      f"   若需瀏覽器，請在 Edge 匯出 cookies.txt 並加上 `--cookies cookies.txt` 參數。",
                      file=sys.stderr)
            elif "This playlist is private" in err_msg:
                print(f"⚠️ [清單權限錯誤] 此播放清單為私人清單。請將清單設為『不公開 (Unlisted)』，或加上 `--cookies` 參數！", file=sys.stderr)
            else:
                print(f"⚠️ 解析播放清單失敗 ({playlist_url}): {e}", file=sys.stderr)
        return videos

    def discover_user_playlists(self) -> List[Dict[str, Any]]:
        """自動掃描帳號下所有的收藏播放清單 (需配合 --browser edge 或 --cookies)"""
        playlists = [
            {"id": "WL", "title": "稍後觀看 (Watch Later)", "url": "https://www.youtube.com/playlist?list=WL"},
            {"id": "LL", "title": "喜歡的影片 (Liked Videos)", "url": "https://www.youtube.com/playlist?list=LL"},
        ]
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info("https://www.youtube.com/feed/playlists", download=False)
                if info and 'entries' in info:
                    for entry in (info.get('entries') or []):
                        if not entry:
                            continue
                        pid = entry.get('id') or ''
                        title = entry.get('title') or '未命名清單'
                        url = entry.get('url') or f"https://www.youtube.com/playlist?list={pid}"
                        if pid and not any(p['id'] == pid for p in playlists):
                            playlists.append({
                                "id": pid,
                                "title": title,
                                "url": url
                            })
        except Exception as e:
            print(f"⚠️ 探索帳號播放清單失敗: {e}", file=sys.stderr)
        return playlists


if __name__ == "__main__":
    fetcher = YouTubeFetcher()
    if len(sys.argv) > 1:
        target = sys.argv[1]
        print(f"🔍 正在解析目標: {target} ...")
        res = fetcher.get_playlist_videos(target, limit=5)
        print(f"✅ 取得 {len(res)} 部影片:")
        for idx, v in enumerate(res, 1):
            print(f"  {idx}. [{v['id']}] {v['title']} (頻道: {v['uploader']})")
    else:
        print("用法: python3 yt_fetcher.py <playlist_url_or_video_url>")
