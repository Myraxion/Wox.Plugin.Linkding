# {
#   "Id": "9d7b4e96-a81d-44a3-a75a-bc828cf5668e",
#   "Name": "i18n:plugin_name",
#   "Description": "i18n:plugin_desc",
#   "Author": "Myraxion",
#   "Version": "1.2.0",
#   "MinWoxVersion": "2.4.2",
#   "Runtime": "PYTHON",
#   "Icon": "svg:<svg clip-rule=\"evenodd\" fill-rule=\"evenodd\" height=\"512\" stroke-linejoin=\"round\" stroke-miterlimit=\"1.5\" viewBox=\"0 0 512 512\" width=\"512\" xmlns=\"http://www.w3.org/2000/svg\"><circle cx=\"255.0164\" cy=\"254.9236\" fill=\"#5856e0\" r=\"224.78528\" stroke-width=\"1.18\"/><g fill=\"none\" stroke=\"#fff\" stroke-width=\"31.25\"><path d=\"m1244.39 1293.95v199.64s-.81 67.89 74.9 68.88c75.98.99 74.88-68.88 74.88-68.88v-199.64\" transform=\"matrix(.70710678 .70710678 -.70710678 .70710678 284.139117 -1684.198509)\"/><path d=\"m1244.39 1293.95v199.64s-.81 67.89 74.9 68.88c75.98.99 74.88-68.88 74.88-68.88v-199.64\" transform=\"matrix(-.70957074 -.70463421 .70463421 -.70957074 235.113139 2195.434643)\"/></g></svg>",
#   "TriggerKeywords": ["ld"],
#   "SupportedOS": ["Windows", "Linux", "Darwin"],
#   "Features": [
#     {
#       "Name": "querySelection"
#     }
#   ],
#   "I18n": {
#     "en_US": {
#       "plugin_name": "Linkding",
#       "plugin_desc": "Search, save, and manage bookmarks from your Linkding instance",
#       "setting_linkding_url_label": "Linkding URL",
#       "setting_linkding_url_tooltip": "Base URL of your Linkding server (e.g. https://linkding.example.com)",
#       "setting_linkding_url_required": "Please configure your Linkding server URL",
#       "setting_api_token_label": "API Token",
#       "setting_api_token_tooltip": "REST API Authorization Token from your Linkding Settings",
#       "setting_api_token_required": "Please configure your Linkding API token",
#       "setting_max_results_label": "Max Results",
#       "setting_max_results_tooltip": "Maximum number of search results to display (default: 20)",
#       "prompt_empty_search": "Type to search bookmarks, or paste a URL to save...",
#       "action_open_url": "Open in Browser",
#       "action_copy_url": "Copy URL",
#       "action_open_in_linkding": "Open in Linkding",
#       "no_bookmarks_found": "No bookmarks found",
#       "no_bookmarks_found_sub": "Press Enter to search in Linkding web interface",
#       "error_auth_failed": "Authentication Failed",
#       "error_auth_failed_sub": "Please check your Linkding API token in settings",
#       "error_network": "Network Connection Error",
#       "error_api": "Linkding API Error",
#       "error_search_bookmarks": "Error searching bookmarks",
#       "error_check_bookmark": "Error checking bookmark",
#       "error_fetch_tags": "Error fetching tags",
#       "error_timeout": "Request Timed Out",
#       "error_timeout_sub": "Connection to Linkding server timed out",
#       "bookmark_already_exists": "⚠️ Already bookmarked",
#       "preview_existing_bookmark": "### ⚠️ Already bookmarked\n- **Title**: {title}\n- **URL**: `{url}`\n- **Existing tags**: {tags}",
#       "preview_save_bookmark": "### 🔖 Save bookmark to Linkding\n- **URL**: `{url}`\n- **Tags**: {tags}\n> Press Enter to save. Linkding will fetch the page title and description in the background.",
#       "preview_no_tags": "None",
#       "prompt_save_bookmark": "Press Enter to save bookmark",
#       "action_save_bookmark": "Save Bookmark",
#       "notify_bookmark_created": "Bookmark saved successfully",
#       "notify_bookmark_failed": "Failed to save bookmark",
#       "no_tags_found": "No tags found",
#       "no_tags_found_sub": "No tags found in your Linkding instance",
#       "no_matching_tags": "No matching tags",
#       "tag_action_select": "Filter bookmarks by this tag",
#       "selection_entry_title": "Linkding Bookmarks",
#       "selection_searching": "Searching bookmarks…",
#       "selection_search_failed": "Bookmark search failed",
#       "selection_bookmarks_found": "{count} bookmarks found",
#       "selection_press_enter_to_expand": "Press Enter to select a bookmark",
#       "selection_press_enter_to_edit": "No bookmarks found · Press Enter to edit search terms",
#       "selection_action_expand": "Expand Bookmark List",
#       "toolbar_tags_found": "{count} tags found",
#       "toolbar_bookmarks_found": "{count} bookmarks found"
#     },
#     "zh_CN": {
#       "plugin_name": "Linkding",
#       "plugin_desc": "在 Linkding 中搜索、保存和管理书签",
#       "setting_linkding_url_label": "Linkding 地址",
#       "setting_linkding_url_tooltip": "Linkding 服务端基础地址（如 https://linkding.example.com）",
#       "setting_linkding_url_required": "请配置 Linkding 服务端地址",
#       "setting_api_token_label": "API Token",
#       "setting_api_token_tooltip": "从 Linkding 设置页面获取的 REST API 认证令牌",
#       "setting_api_token_required": "请配置 Linkding API 令牌",
#       "setting_max_results_label": "最大显示数量",
#       "setting_max_results_tooltip": "搜索结果最大显示条数（默认：20）",
#       "prompt_empty_search": "输入关键字搜索书签，或粘贴 URL 保存...",
#       "action_open_url": "在浏览器中打开",
#       "action_copy_url": "复制链接",
#       "action_open_in_linkding": "在 Linkding 中打开",
#       "no_bookmarks_found": "未找到相关书签",
#       "no_bookmarks_found_sub": "按回车在 Linkding 网页中搜索",
#       "error_auth_failed": "认证失败",
#       "error_auth_failed_sub": "请在设置中检查 Linkding API 令牌",
#       "error_network": "网络连接错误",
#       "error_api": "Linkding API 错误",
#       "error_search_bookmarks": "搜索书签失败",
#       "error_check_bookmark": "检查书签失败",
#       "error_fetch_tags": "获取标签失败",
#       "error_timeout": "请求超时",
#       "error_timeout_sub": "连接 Linkding 服务器超时",
#       "bookmark_already_exists": "⚠️ 该 URL 已收藏",
#       "preview_existing_bookmark": "### ⚠️ 该 URL 已收藏\n- **标题**：{title}\n- **网址**：`{url}`\n- **已有标签**：{tags}",
#       "preview_save_bookmark": "### 🔖 保存书签至 Linkding\n- **目标网址**：`{url}`\n- **标签**：{tags}\n> 按 Enter 立即保存，Linkding 将在后台自动抓取网页标题和描述",
#       "preview_no_tags": "无",
#       "prompt_save_bookmark": "按回车添加书签",
#       "action_save_bookmark": "保存书签",
#       "notify_bookmark_created": "书签添加成功",
#       "notify_bookmark_failed": "书签保存失败",
#       "no_tags_found": "未找到标签",
#       "no_tags_found_sub": "Linkding 实例中暂无标签",
#       "no_matching_tags": "未找到匹配的标签",
#       "tag_action_select": "按回车筛选此标签下的书签",
#       "selection_entry_title": "Linkding 书签",
#       "selection_searching": "正在查询书签…",
#       "selection_search_failed": "书签查询失败",
#       "selection_bookmarks_found": "找到 {count} 个相关书签",
#       "selection_press_enter_to_expand": "按回车选择书签",
#       "selection_press_enter_to_edit": "未找到书签 · 按回车修改搜索词",
#       "selection_action_expand": "展开书签列表",
#       "toolbar_tags_found": "共 {count} 个标签",
#       "toolbar_bookmarks_found": "共 {count} 个书签"
#     }
#   },
#   "SettingDefinitions": [
#     {
#       "Type": "textbox",
#       "Value": {
#         "Key": "linkding_url",
#         "Label": "i18n:setting_linkding_url_label",
#         "DefaultValue": "",
#         "Tooltip": "i18n:setting_linkding_url_tooltip",
#         "Validators": [
#           {
#             "Type": "not_empty",
#             "Value": {}
#           }
#         ]
#       },
#       "IsPlatformSpecific": false
#     },
#     {
#       "Type": "textbox",
#       "Value": {
#         "Key": "api_token",
#         "Label": "i18n:setting_api_token_label",
#         "DefaultValue": "",
#         "Tooltip": "i18n:setting_api_token_tooltip",
#         "Validators": [
#           {
#             "Type": "not_empty",
#             "Value": {}
#           }
#         ]
#       },
#       "IsPlatformSpecific": false
#     },
#     {
#       "Type": "textbox",
#       "Value": {
#         "Key": "max_results",
#         "Label": "i18n:setting_max_results_label",
#         "DefaultValue": "20",
#         "Tooltip": "i18n:setting_max_results_tooltip",
#         "Validators": [
#           {
#             "Type": "is_number",
#             "Value": {
#               "IsInteger": true,
#               "IsFloat": false
#             }
#           }
#         ]
#       },
#       "IsPlatformSpecific": false
#     }
#   ],
#   "QueryRequirements": {
#     "AnyQuery": [
#       {
#         "SettingKey": "linkding_url",
#         "Validators": [
#           {
#             "Type": "not_empty",
#             "Value": {}
#           }
#         ],
#         "Message": "i18n:setting_linkding_url_required"
#       },
#       {
#         "SettingKey": "api_token",
#         "Validators": [
#           {
#             "Type": "not_empty",
#             "Value": {}
#           }
#         ],
#         "Message": "i18n:setting_api_token_required"
#       }
#     ],
#     "QueryWithoutCommand": [],
#     "QueryWithCommand": {}
#   }
# }

"""
Wox Linkding Plugin

Single-file Python SDK plugin integrating Wox launcher with Linkding.
"""

from datetime import datetime, timezone
from typing import Any, Awaitable, Callable, Dict, List, Optional
import asyncio
import base64
import gzip
import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

from wox_plugin import (
    ActionContext,
    ChangeQueryParam,
    Context,
    CopyParams,
    CopyType,
    Plugin,
    PluginInitParams,
    PublicAPI,
    Query,
    QueryLayout,
    QueryResponse,
    QueryType,
    Result,
    ResultAction,
    ResultTail,
    ResultTailTextCategory,
    ResultTailType,
    SelectionType,
    ToolbarMsg,
    UpdatableResult,
    WoxImage,
    WoxImageType,
    WoxPreview,
    WoxPreviewListData,
    WoxPreviewListItem,
    WoxPreviewType,
)

LINKDING_ICON_SVG = (
    '<svg clip-rule="evenodd" fill-rule="evenodd" height="512" stroke-linejoin="round" '
    'stroke-miterlimit="1.5" viewBox="0 0 512 512" width="512" xmlns="http://www.w3.org/2000/svg">'
    '<circle cx="255.0164" cy="254.9236" fill="#5856e0" r="224.78528" stroke-width="1.18"/>'
    '<g fill="none" stroke="#fff" stroke-width="31.25">'
    '<path d="m1244.39 1293.95v199.64s-.81 67.89 74.9 68.88c75.98.99 74.88-68.88 74.88-68.88v-199.64" '
    'transform="matrix(.70710678 .70710678 -.70710678 .70710678 284.139117 -1684.198509)"/>'
    '<path d="m1244.39 1293.95v199.64s-.81 67.89 74.9 68.88c75.98.99 74.88-68.88 74.88-68.88v-199.64" '
    'transform="matrix(-.70957074 -.70463421 .70463421 -.70957074 235.113139 2195.434643)"/>'
    '</g></svg>'
)

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Wox.Plugin.Linkding/1.2.0"

IPV4_REGEX = re.compile(
    r"^(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)(?::\d+)?(?:[/?#].*)?$"
)
DOMAIN_REGEX = re.compile(
    r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9_-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}(?::\d+)?(?:[/?#].*)?$",
    re.IGNORECASE,
)
LOCALHOST_REGEX = re.compile(
    r"^localhost(?::\d+)?(?:[/?#].*)?$",
    re.IGNORECASE,
)


ACTION_SEARCH_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
    'fill="none" stroke="var(--wox-theme-icon-color)" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>'
)
ACTION_OPEN_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
    'fill="none" stroke="var(--wox-theme-icon-color)" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M14 5h5v5M19 5l-9 9"/>'
    '<path d="M13 7H6a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2v-7"/></svg>'
)


class _QueryPublication:
    """Own one query's publication lifetime and pending expansion."""

    def __init__(self, api: Optional[PublicAPI], ctx: Context) -> None:
        self._api = api
        self._ctx = ctx
        self._active = True
        self._selection: Optional[asyncio.Task[Optional[Result]]] = None

    @property
    def active(self) -> bool:
        return self._active

    def close(self) -> None:
        self._active = False
        if self._selection and not self._selection.done():
            self._selection.cancel()

    def start_selection(
        self, load: Callable[[], Awaitable[Result]], prepare: Callable[[Result], None],
    ) -> Callable[[Context, ActionContext], Awaitable[None]]:
        self._selection = asyncio.create_task(self._publish_selection(load, prepare))
        return self._expand_when_ready

    async def _publish_selection(
        self, load: Callable[[], Awaitable[Result]], prepare: Callable[[Result], None],
    ) -> Optional[Result]:
        result = await load()
        if not self._active:
            return None
        prepare(result)
        updated = await self._update(UpdatableResult(
            id=result.id, sub_title=result.sub_title, preview=result.preview,
            actions=result.actions,
        ))
        return result if updated else None

    async def publish_icons(self, make_update: Callable[[], Optional[UpdatableResult]]) -> None:
        if self._selection is not None and await self._selection_result() is None:
            return
        if self._active:
            # Keep the initial preview unchanged until its content is accepted.
            update = make_update()
            if update is not None:
                await self._update(update)

    async def _selection_result(self) -> Optional[Result]:
        if self._selection is None:
            return None
        try:
            return await asyncio.shield(self._selection)
        except asyncio.CancelledError:
            return None

    async def _expand_when_ready(self, ctx: Context, action_ctx: ActionContext) -> None:
        result = await self._selection_result()
        if not result or not result.actions or not self._active or not self._api:
            return
        if not await self._api.is_visible(ctx) or not self._active:
            return
        action = result.actions[0].action
        if action:
            await action(ctx, action_ctx)

    async def _update(self, update: UpdatableResult) -> bool:
        if not self._api:
            return False
        try:
            # Fast background work may finish before Wox displays the row.
            for _ in range(5):
                if not self._active:
                    return False
                if await self._api.update_result(self._ctx, update):
                    return True
                await asyncio.sleep(0.02)
        except Exception:
            # A closed launcher or disconnected host must not break future queries.
            return False
        return False


class _IndexedBookmark:
    """Compact, slots-only bookmark record for low-memory, sub-ms in-memory search."""

    __slots__ = (
        "bm_id",
        "url",
        "title",
        "favicon_url",
        "tag_names",
        "date_added",
        "date_modified",
        "title_lower",
        "url_lower",
        "extra_lower",
    )

    def __init__(self, bookmark: Dict[str, Any]) -> None:
        self.bm_id: Any = bookmark.get("id")
        self.url: str = bookmark.get("url") or ""
        self.title: str = bookmark.get("title") or bookmark.get("website_title") or ""
        self.favicon_url: str = bookmark.get("favicon_url") or ""
        raw_tags = bookmark.get("tag_names") or []
        self.tag_names: tuple[str, ...] = tuple(sys.intern(t) for t in raw_tags if isinstance(t, str) and t)
        self.date_added: str = bookmark.get("date_added") or ""
        self.date_modified: str = bookmark.get("date_modified") or ""
        self.title_lower: str = self.title.lower()
        self.url_lower: str = self.url.lower()
        desc = bookmark.get("description") or bookmark.get("website_description") or ""
        notes = bookmark.get("notes") or ""
        parts = [p for p in (desc.lower(), notes.lower(), " ".join(t.lower() for t in self.tag_names)) if p]
        self.extra_lower: str = "\n".join(parts)

    def matches_term(self, term: str) -> bool:
        return term in self.title_lower or term in self.url_lower or term in self.extra_lower

    def to_dict(self) -> Dict[str, Any]:
        data: Dict[str, Any] = {
            "url": self.url,
            "title": self.title,
            "tag_names": list(self.tag_names),
        }
        if self.bm_id is not None:
            data["id"] = self.bm_id
        if self.favicon_url:
            data["favicon_url"] = self.favicon_url
        return data


class _BookmarkIndex:
    """In-memory bookmark & tag index synced from Linkding in the background."""

    def __init__(self) -> None:
        self._by_key: Dict[Any, _IndexedBookmark] = {}
        self._entries: List[_IndexedBookmark] = []
        self._tag_to_indices: Dict[str, List[int]] = {}
        self._all_tags: List[str] = []
        self._by_url: Dict[str, _IndexedBookmark] = {}
        self.ready: bool = False
        self.last_sync_time: float = 0.0
        self.last_full_sync_time: float = 0.0
        self.last_modified_iso: str = ""

    def clear(self) -> None:
        self._by_key.clear()
        self._entries.clear()
        self._tag_to_indices.clear()
        self._all_tags.clear()
        self._by_url.clear()
        self.ready = False
        self.last_sync_time = 0.0
        self.last_full_sync_time = 0.0
        self.last_modified_iso = ""

    def is_stale(self, now: float, ttl: float) -> bool:
        return not self.ready or (now - self.last_sync_time) >= ttl

    def needs_full_sync(self, now: float, full_ttl: float) -> bool:
        return not self.ready or not self.last_modified_iso or (now - self.last_full_sync_time) >= full_ttl

    @staticmethod
    def _bookmark_key(bm: Dict[str, Any]) -> Any:
        bm_id = bm.get("id")
        return ("id", bm_id) if bm_id is not None else ("url", bm.get("url", ""))

    @classmethod
    def build_state(
        cls, entries_by_key: Dict[Any, _IndexedBookmark],
    ) -> tuple[List[_IndexedBookmark], Dict[str, List[int]], List[str], Dict[str, _IndexedBookmark], str]:
        entries = sorted(
            entries_by_key.values(),
            key=lambda e: (e.date_added, e.bm_id or 0),
            reverse=True,
        )
        tag_to_indices: Dict[str, List[int]] = {}
        tag_display: Dict[str, str] = {}
        by_url: Dict[str, _IndexedBookmark] = {}
        max_modified = ""

        for idx, entry in enumerate(entries):
            if entry.url:
                by_url[entry.url] = entry
                stripped = entry.url.rstrip("/")
                if stripped and stripped not in by_url:
                    by_url[stripped] = entry
            modified = entry.date_modified or entry.date_added
            if modified > max_modified:
                max_modified = modified
            for tag in entry.tag_names:
                t_lower = tag.lower()
                if t_lower not in tag_to_indices:
                    tag_to_indices[t_lower] = [idx]
                    tag_display[t_lower] = tag
                else:
                    tag_to_indices[t_lower].append(idx)

        all_tags = sorted(tag_display.values(), key=lambda t: (-len(tag_to_indices[t.lower()]), t.lower()))
        return entries, tag_to_indices, all_tags, by_url, max_modified

    def commit_state(
        self,
        entries_by_key: Dict[Any, _IndexedBookmark],
        entries: List[_IndexedBookmark],
        tag_to_indices: Dict[str, List[int]],
        all_tags: List[str],
        by_url: Dict[str, _IndexedBookmark],
        max_modified: str,
        *,
        now: float,
        is_full: bool,
    ) -> None:
        self._by_key = entries_by_key
        self._entries = entries
        self._tag_to_indices = tag_to_indices
        self._all_tags = all_tags
        self._by_url = by_url
        self.ready = True
        self.last_sync_time = now
        if is_full:
            self.last_full_sync_time = now
        self.last_modified_iso = max_modified or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    def snapshot_by_key(self) -> Dict[Any, _IndexedBookmark]:
        return dict(self._by_key)

    def upsert_local(self, bookmark: Dict[str, Any]) -> None:
        updated = dict(self._by_key)
        updated[self._bookmark_key(bookmark)] = _IndexedBookmark(bookmark)
        entries, tag_to_indices, all_tags, by_url, max_modified = self.build_state(updated)
        self.commit_state(
            updated, entries, tag_to_indices, all_tags, by_url, max_modified,
            now=self.last_sync_time or time.time(), is_full=False,
        )

    @staticmethod
    def _parse_query(query: str) -> tuple[List[str], List[str]]:
        required_tags: List[str] = []
        text_terms: List[str] = []
        for tok in query.strip().split():
            if tok.startswith("#") and len(tok) > 1:
                required_tags.append(tok[1:].lower())
            else:
                text_terms.append(tok.lower())
        return required_tags, text_terms

    def _candidate_indices(self, required_tags: List[str]) -> Optional[List[int]]:
        if not required_tags:
            return None
        posting_lists: List[List[int]] = []
        for tag in required_tags:
            indices = self._tag_to_indices.get(tag)
            if not indices:
                return []
            posting_lists.append(indices)
        if len(posting_lists) == 1:
            return posting_lists[0]
        posting_lists.sort(key=len)
        common = set(posting_lists[0])
        for plist in posting_lists[1:]:
            common.intersection_update(plist)
            if not common:
                return []
        return [idx for idx in posting_lists[0] if idx in common]

    def search(self, query: str, limit: int) -> Dict[str, Any]:
        required_tags, text_terms = self._parse_query(query)
        candidate_indices = self._candidate_indices(required_tags)
        entries = self._entries

        if not text_terms:
            if candidate_indices is None:
                return {
                    "count": len(entries),
                    "results": [e.to_dict() for e in entries[:limit]],
                }
            return {
                "count": len(candidate_indices),
                "results": [entries[i].to_dict() for i in candidate_indices[:limit]],
            }

        candidates = entries if candidate_indices is None else [entries[i] for i in candidate_indices]
        b0: List[_IndexedBookmark] = []
        b1: List[_IndexedBookmark] = []
        b2: List[_IndexedBookmark] = []
        total = 0

        if len(text_terms) == 1:
            t0 = text_terms[0]
            for entry in candidates:
                if t0 in entry.title_lower:
                    total += 1
                    if len(b0) < limit:
                        b0.append(entry)
                elif t0 in entry.url_lower:
                    total += 1
                    if len(b1) < limit:
                        b1.append(entry)
                elif t0 in entry.extra_lower:
                    total += 1
                    if len(b2) < limit:
                        b2.append(entry)
        else:
            for entry in candidates:
                if not all(entry.matches_term(term) for term in text_terms):
                    continue
                total += 1
                title_l = entry.title_lower
                if all(term in title_l for term in text_terms):
                    if len(b0) < limit:
                        b0.append(entry)
                elif any(term in title_l or term in entry.url_lower for term in text_terms):
                    if len(b1) < limit:
                        b1.append(entry)
                elif len(b2) < limit:
                    b2.append(entry)

        return {"count": total, "results": [e.to_dict() for e in (b0 + b1 + b2)[:limit]]}

    def cooccurring_tags(self, prefix_query: str) -> Dict[str, int]:
        required_tags, text_terms = self._parse_query(prefix_query)
        candidate_indices = self._candidate_indices(required_tags)
        entries = self._entries
        candidates = entries if candidate_indices is None else [entries[i] for i in candidate_indices]

        tag_counts: Dict[str, int] = {}
        if not text_terms:
            for entry in candidates:
                for tag in entry.tag_names:
                    tag_counts[tag] = tag_counts.get(tag, 0) + 1
        elif len(text_terms) == 1:
            t0 = text_terms[0]
            for entry in candidates:
                if t0 in entry.title_lower or t0 in entry.url_lower or t0 in entry.extra_lower:
                    for tag in entry.tag_names:
                        tag_counts[tag] = tag_counts.get(tag, 0) + 1
        else:
            for entry in candidates:
                if all(entry.matches_term(term) for term in text_terms):
                    for tag in entry.tag_names:
                        tag_counts[tag] = tag_counts.get(tag, 0) + 1
        return tag_counts

    def get_tags(self) -> List[str]:
        return list(self._all_tags)

    def find_by_url(self, url: str) -> Optional[Dict[str, Any]]:
        hit = self._by_url.get(url)
        if hit is None:
            stripped = url.rstrip("/")
            hit = self._by_url.get(stripped) or self._by_url.get(stripped + "/")
        return hit.to_dict() if hit is not None else None


class LinkdingPlugin(Plugin):
    def __init__(self, *, auto_sync: bool = True) -> None:
        self.api: Optional[PublicAPI] = None
        self.linkding_url: str = ""
        self.api_token: str = ""
        self.max_results: int = 20
        self._auto_sync: bool = auto_sync
        self._index: _BookmarkIndex = _BookmarkIndex()
        self._index_version: int = 0
        self._sync_task: Optional[asyncio.Task[bool]] = None
        self.INDEX_PAGE_SIZE: int = 500
        self.INDEX_SYNC_TTL: float = 300.0
        self.INDEX_FULL_SYNC_TTL: float = 1800.0
        self._tag_cache: Optional[List[str]] = None
        self._tag_cache_time: float = 0.0
        self._tag_cache_version = 0
        self.TAG_CACHE_TTL: float = 300.0
        self._bookmark_cache: Dict[tuple[str, int], tuple[float, Dict[str, Any]]] = {}
        self._bookmark_cache_version = 0
        self.BOOKMARK_CACHE_TTL: float = 30.0
        self._publication: Optional[_QueryPublication] = None
        self._favicon_cache: Dict[str, tuple[float, Optional[WoxImage]]] = {}
        self._favicon_downloads: Dict[str, asyncio.Task[Optional[WoxImage]]] = {}
        self._favicon_refreshes: set[asyncio.Task[None]] = set()
        self.FAVICON_CACHE_TTL = 300.0

    TOOLBAR_MSG_ID = "linkding:status"

    def _create_request(
        self,
        url: str,
        data: Optional[bytes] = None,
        method: Optional[str] = None,
        content_type: Optional[str] = None,
    ) -> urllib.request.Request:
        headers = {
            "Authorization": f"Token {self.api_token}",
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "User-Agent": USER_AGENT,
        }
        if content_type:
            headers["Content-Type"] = content_type
        if method:
            return urllib.request.Request(url, data=data, headers=headers, method=method)
        return urllib.request.Request(url, data=data, headers=headers)

    async def init(self, ctx: Context, params: PluginInitParams) -> None:
        self.api = params.api
        await self.api.on_setting_changed(ctx, self._on_setting_changed)
        if hasattr(self.api, "on_leave_plugin_query"):
            await self.api.on_leave_plugin_query(ctx, self._on_leave_plugin_query)

        raw_url = await self.api.get_setting(ctx, "linkding_url")
        self.linkding_url = raw_url.strip().rstrip("/") if raw_url else ""

        raw_token = await self.api.get_setting(ctx, "api_token")
        self.api_token = raw_token.strip() if raw_token else ""

        raw_max = await self.api.get_setting(ctx, "max_results")
        self.max_results = int(raw_max) if raw_max and raw_max.strip().isdigit() else 20

        if self._auto_sync and self.linkding_url and self.api_token:
            self._schedule_sync()

    async def _on_leave_plugin_query(self, ctx: Context) -> None:
        self._end_query()
        await self._clear_status(ctx)

    def _end_query(self) -> None:
        if self._publication:
            self._publication.close()
        self._publication = None

    async def _show_status(self, ctx: Context, text: str) -> None:
        if self.api and hasattr(self.api, "show_toolbar_msg"):
            msg = ToolbarMsg(
                id=self.TOOLBAR_MSG_ID,
                title=text,
                icon=WoxImage.new_svg(LINKDING_ICON_SVG),
            )
            await self.api.show_toolbar_msg(ctx, msg)

    async def _clear_status(self, ctx: Context) -> None:
        if self.api and hasattr(self.api, "clear_toolbar_msg"):
            await self.api.clear_toolbar_msg(ctx, self.TOOLBAR_MSG_ID)

    def _invalidate_data_caches(self, *, include_tags: bool = True) -> None:
        # In-flight responses also lose permission to populate these caches.
        self._bookmark_cache_version += 1
        self._bookmark_cache.clear()
        if include_tags:
            self._tag_cache_version += 1
            self._tag_cache = None
            self._tag_cache_time = 0.0

    def _invalidate_index(self) -> None:
        self._index_version += 1
        if self._sync_task and not self._sync_task.done():
            self._sync_task.cancel()
        self._sync_task = None
        self._index.clear()

    def _schedule_sync(self, *, force_full: bool = False) -> Optional[asyncio.Task[bool]]:
        if not self.linkding_url or not self.api_token:
            return None
        if self._sync_task and not self._sync_task.done():
            if not force_full:
                return self._sync_task
            self._sync_task.cancel()
        task = asyncio.create_task(self.sync_index(force_full=force_full))
        self._sync_task = task
        return task

    def _ensure_index_fresh(self) -> None:
        if not self._auto_sync or not self.linkding_url or not self.api_token:
            return
        if self._index.is_stale(time.time(), self.INDEX_SYNC_TTL):
            self._schedule_sync()

    async def sync_index(self, *, force_full: bool = False) -> bool:
        if not self.linkding_url or not self.api_token:
            return False
        version = self._index_version
        now = time.time()
        is_full = force_full or self._index.needs_full_sync(now, self.INDEX_FULL_SYNC_TTL)

        if is_full:
            start_url = f"{self.linkding_url}/api/bookmarks/?limit={self.INDEX_PAGE_SIZE}&offset=0"
            base_by_key: Dict[Any, _IndexedBookmark] = {}
        else:
            since = urllib.parse.quote(self._index.last_modified_iso, safe="")
            start_url = f"{self.linkding_url}/api/bookmarks/?modified_since={since}&limit={self.INDEX_PAGE_SIZE}"
            base_by_key = self._index.snapshot_by_key()

        try:
            state = await asyncio.to_thread(self._sync_index_worker, start_url, base_by_key)
        except Exception:
            return False

        if version != self._index_version:
            return False

        entries_by_key, entries, tag_to_indices, all_tags, by_url, max_modified = state
        self._index.commit_state(
            entries_by_key, entries, tag_to_indices, all_tags, by_url, max_modified,
            now=time.time(), is_full=is_full,
        )
        return True

    def _sync_index_worker(
        self, start_url: str, base_by_key: Dict[Any, _IndexedBookmark],
    ) -> tuple[Dict[Any, _IndexedBookmark], List[_IndexedBookmark], Dict[str, List[int]], List[str], Dict[str, _IndexedBookmark], str]:
        next_url: Optional[str] = start_url
        seen_urls: set[str] = set()
        while next_url and next_url not in seen_urls:
            seen_urls.add(next_url)
            req = self._create_request(next_url)
            resp_data = self._fetch_json_http(req)
            results = resp_data.get("results", [])
            for bm in results:
                if isinstance(bm, dict):
                    base_by_key[_BookmarkIndex._bookmark_key(bm)] = _IndexedBookmark(bm)
            raw_next = resp_data.get("next")
            next_url = raw_next if isinstance(raw_next, str) and raw_next else None
        entries, tag_to_indices, all_tags, by_url, max_modified = _BookmarkIndex.build_state(base_by_key)
        return base_by_key, entries, tag_to_indices, all_tags, by_url, max_modified

    async def _on_setting_changed(self, ctx: Context, key: str, value: str) -> None:
        if key in ("linkding_url", "api_token", "max_results"):
            self._end_query()
            self._invalidate_data_caches(include_tags=key != "max_results")
        if key in ("linkding_url", "api_token"):
            self._invalidate_index()
            self._favicon_cache.clear()
            for task in self._favicon_downloads.values():
                task.cancel()
            self._favicon_downloads.clear()
        if key == "linkding_url":
            self.linkding_url = value.strip().rstrip("/") if value else ""
        elif key == "api_token":
            self.api_token = value.strip() if value else ""
        elif key == "max_results":
            self.max_results = int(value) if value and value.strip().isdigit() else 20
        if key in ("linkding_url", "api_token") and self._auto_sync and self.linkding_url and self.api_token:
            self._schedule_sync(force_full=True)

    async def query(self, ctx: Context, query: Query) -> QueryResponse:
        self._end_query()
        publication = _QueryPublication(self.api, ctx)
        self._publication = publication
        response = await self._query(ctx, query, publication)
        self._prepare_favicons(response.results, publication)
        return response

    def _bookmark_icon(self, bookmark: Dict[str, Any]) -> WoxImage:
        url = bookmark.get("favicon_url")
        return WoxImage.new_url(url) if url else WoxImage.new_svg(LINKDING_ICON_SVG)

    def _prepare_favicons(
        self, results: List[Result], publication: _QueryPublication,
    ) -> None:
        # URL icons are internal markers until replaced with cached data or the
        # Linkding SVG. Never delegate the fallback to Wox's generic placeholder.
        for result in results:
            preview_data = (
                WoxPreviewListData.from_json(json.loads(result.preview.preview_data))
                if result.preview.preview_type == WoxPreviewType.LIST
                else None
            )
            icons = [result.icon]
            if preview_data:
                icons.extend(item.icon for item in preview_data.items if item.icon)
            pending: List[tuple[WoxImage, str]] = []
            preview_changed = False
            for icon in icons:
                if icon.image_type != WoxImageType.URL:
                    continue
                url = icon.image_data
                cached = self._favicon_cache.get(url)
                fresh = cached is not None and time.time() - cached[0] < self.FAVICON_CACHE_TTL
                replacement = cached[1] if fresh and cached else None
                replacement = replacement or WoxImage.new_svg(LINKDING_ICON_SVG)
                icon.image_type, icon.image_data = replacement.image_type, replacement.image_data
                if icon is not result.icon:
                    preview_changed = True
                if not fresh:
                    pending.append((icon, url))
            if preview_data and preview_changed:
                result.preview.preview_data = preview_data.to_json()
            if pending and publication.active:
                task = asyncio.create_task(
                    self._refresh_favicons(result, preview_data, pending, publication)
                )
                self._favicon_refreshes.add(task)
                task.add_done_callback(self._favicon_refreshes.discard)

    async def _refresh_favicons(
        self, result: Result, preview_data: Optional[WoxPreviewListData],
        pending: List[tuple[WoxImage, str]], publication: _QueryPublication,
    ) -> None:
        images = await asyncio.gather(*(self._get_favicon(url) for _, url in pending))

        def make_update() -> Optional[UpdatableResult]:
            changed = False
            for (icon, _), image in zip(pending, images):
                if image:
                    icon.image_type, icon.image_data = image.image_type, image.image_data
                    changed = True
            if not changed:
                return None
            if preview_data:
                result.preview.preview_data = preview_data.to_json()
            return UpdatableResult(
                id=result.id,
                icon=result.icon if any(icon is result.icon for icon, _ in pending) else None,
                preview=result.preview if preview_data else None,
            )

        await publication.publish_icons(make_update)

    async def _get_favicon(self, url: str) -> Optional[WoxImage]:
        cached = self._favicon_cache.get(url)
        if cached and time.time() - cached[0] < self.FAVICON_CACHE_TTL:
            return cached[1]
        task = self._favicon_downloads.get(url)
        if task is None:
            task = asyncio.create_task(self._download_favicon(url))
            self._favicon_downloads[url] = task
        return await asyncio.shield(task)

    async def _download_favicon(self, url: str) -> Optional[WoxImage]:
        try:
            image = await asyncio.to_thread(self._fetch_favicon_http, url)
            self._favicon_cache[url] = (time.time(), image)
            return image
        finally:
            if self._favicon_downloads.get(url) is asyncio.current_task():
                self._favicon_downloads.pop(url, None)

    def _fetch_favicon_http(self, url: str) -> Optional[WoxImage]:
        # Favicons are static resources, not API calls. In particular, never send
        # the API token to a favicon URL or its redirects.
        request = urllib.request.Request(url, headers={"Accept": "image/*", "User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                data = response.read()
                mime = response.headers.get_content_type()
            if not data or not mime.startswith("image/"):
                return None
            if mime == "image/svg+xml":
                return WoxImage.new_svg(data.decode("utf-8"))
            encoded = base64.b64encode(data).decode("ascii")
            return WoxImage.new_base64(f"data:{mime};base64,{encoded}")
        except (OSError, ValueError, http.client.HTTPException):
            return None

    async def _query(self, ctx: Context, query: Query, publication: _QueryPublication) -> QueryResponse:
        is_selection = query.type == QueryType.SELECTION
        if is_selection:
            raw_search = (
                query.selection.text
                if query.selection and query.selection.type == SelectionType.TEXT
                else ""
            )
        else:
            raw_search = query.search or ""
        search_text = raw_search.strip()

        if not search_text:
            await self._clear_status(ctx)
            sub_title = (
                f"Linkding: {self.linkding_url}"
                if self.linkding_url
                else "i18n:prompt_empty_search"
            )
            layout = QueryLayout(result_preview_width_ratio=0.6) if is_selection else QueryLayout()
            return QueryResponse(
                results=[
                    Result(
                        id="prompt:empty",
                        title="i18n:prompt_empty_search",
                        sub_title=sub_title,
                        icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    )
                ],
                layout=layout,
            )

        # Smart pattern recognition (ADR-0002)
        # URLs trigger bookmark creation; # prefixes trigger tag exploration
        url, _ = self._parse_url_and_tags(search_text)
        if url:
            await self._clear_status(ctx)
            if is_selection:
                return await self._handle_url_input(ctx, search_text, is_selection=True)
            return await self._handle_url_input(ctx, search_text)

        if not is_selection:
            tokens = raw_search.split()
            is_typing_tag = False
            tag_prefix = ""
            selected_tags: set[str] = set()
            raw_prefix = ""

            if search_text == "#":
                is_typing_tag = True
                tag_prefix = ""
                raw_prefix = ""
            elif not raw_search.endswith(" ") and tokens and tokens[-1].startswith("#"):
                is_typing_tag = True
                last_token = tokens[-1]
                tag_prefix = last_token[1:]
                last_hash_idx = raw_search.rfind("#")
                raw_prefix = raw_search[:last_hash_idx]
                selected_tags = set(re.findall(r"#([^\s#]+)", raw_prefix))

            if is_typing_tag:
                return await self._handle_tag_browsing(
                    ctx, query, tag_prefix, selected_tags=selected_tags, raw_prefix=raw_prefix
                )

        if is_selection:
            return await self._handle_selection_bookmark_search(ctx, query, search_text, publication)

        return await self._search_bookmarks(ctx, search_text)

    async def _search_bookmarks(self, ctx: Context, search_text: str) -> QueryResponse:
        encoded_q = urllib.parse.quote(search_text)
        try:
            resp_data = await self._load_bookmarks(search_text, self.max_results)
        except Exception as e:
            await self._clear_status(ctx)
            return QueryResponse(
                results=[self._error_result(e, "i18n:error_search_bookmarks")],
            )

        raw_bookmarks: List[Dict[str, Any]] = resp_data.get("results", [])
        total_count = resp_data.get("count", len(raw_bookmarks))
        await self._show_status(ctx, await self._translate(ctx, "toolbar_bookmarks_found", count=total_count))

        web_search_url = f"{self.linkding_url}/bookmarks?q={encoded_q}"

        if not raw_bookmarks:
            return QueryResponse(
                results=[
                    Result(
                        id="bookmark:empty",
                        title="i18n:no_bookmarks_found",
                        sub_title="i18n:no_bookmarks_found_sub",
                        icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                        actions=[
                            ResultAction(
                                name="i18n:action_open_in_linkding",
                                icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                                is_default=True,
                                action=self._create_open_url_action(web_search_url),
                            )
                        ],
                    )
                ]
            )

        return QueryResponse(results=[
            self._bookmark_result(item, web_search_url, float(len(raw_bookmarks) - index))
            for index, item in enumerate(raw_bookmarks)
        ])

    def _bookmark_result(
        self, bookmark: Dict[str, Any], web_search_url: str, score: float = 0.0,
    ) -> Result:
        bookmark_id = bookmark.get("id")
        url = bookmark.get("url", "")
        tags = " ".join(f"#{tag}" for tag in bookmark.get("tag_names") or [])
        return Result(
            id=f"bookmark:{bookmark_id}" if bookmark_id is not None else f"bookmark:{url}",
            title=bookmark.get("title") or bookmark.get("website_title") or url,
            sub_title=f"{url} · {tags}" if tags else url,
            icon=self._bookmark_icon(bookmark),
            score=score,
            actions=[
                ResultAction(
                    name="i18n:action_open_url", icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    is_default=True, action=self._create_open_url_action(url),
                ),
                ResultAction(
                    name="i18n:action_copy_url", icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    action=self._create_copy_url_action(url),
                ),
                ResultAction(
                    name="i18n:action_open_in_linkding", icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    action=self._create_open_url_action(web_search_url),
                ),
            ],
        )

    async def _handle_selection_bookmark_search(
        self, ctx: Context, query: Query, search_text: str, publication: _QueryPublication,
    ) -> QueryResponse:
        expand = publication.start_selection(
            lambda: self._load_selection_bookmark_result(ctx, query, search_text),
            lambda result: self._prepare_favicons([result], publication),
        )

        return QueryResponse(
            results=[self._selection_entry(
                "i18n:selection_searching",
                [WoxPreviewListItem(title="i18n:selection_searching", icon=WoxImage.new_svg(LINKDING_ICON_SVG))],
                self._selection_actions(search_text, expand),
            )],
            layout=QueryLayout(result_preview_width_ratio=0.6),
        )

    async def _load_selection_bookmark_result(
        self, ctx: Context, query: Query, search_text: str,
    ) -> Result:
        try:
            await self._clear_status(ctx)
            resp_data = await self._load_bookmarks(search_text, self.max_results)
            trigger_keyword = query.trigger_keyword or "ld"
            if not query.trigger_keyword and self.api:
                # Resolve in the background so Enter needs no settings read.
                configured_keywords = json.loads(
                    await self.api.get_setting(ctx, "TriggerKeywords") or "[]"
                )
                trigger_keyword = next((keyword for keyword in configured_keywords if keyword != "*"), "ld")
            return await self._selection_bookmark_result(
                ctx, search_text, trigger_keyword, resp_data.get("results", []),
            )
        except Exception as e:
            error = self._error_result(e, "i18n:selection_search_failed")
            status = (
                error.title if error.id in ("error:auth", "error:network", "error:timeout")
                else "i18n:selection_search_failed"
            )
            return self._selection_entry(status, [WoxPreviewListItem(title=status)], [])

    def _selection_entry(
        self, subtitle: str, items: List[WoxPreviewListItem], actions: List[ResultAction],
    ) -> Result:
        return Result(
            id="selection:bookmarks",
            title="i18n:selection_entry_title",
            sub_title=subtitle,
            icon=WoxImage.new_svg(LINKDING_ICON_SVG),
            preview=WoxPreview(
                preview_type=WoxPreviewType.LIST,
                preview_data=WoxPreviewListData(items=items).to_json(),
            ),
            actions=actions,
        )

    def _selection_actions(
        self, search_text: str, expand: Callable[[Context, ActionContext], Awaitable[None]],
    ) -> List[ResultAction]:
        return [
            ResultAction(
                name="i18n:selection_action_expand", icon=WoxImage.new_svg(ACTION_SEARCH_SVG),
                is_default=True, prevent_hide_after_action=True, action=expand,
            ),
            ResultAction(
                name="i18n:action_open_in_linkding", icon=WoxImage.new_svg(ACTION_OPEN_SVG),
                action=self._create_open_url_action(
                    f"{self.linkding_url}/bookmarks?q={urllib.parse.quote(search_text)}"
                ),
            ),
        ]

    async def _selection_bookmark_result(
        self, ctx: Context, search_text: str, trigger_keyword: str, bookmarks: List[Dict[str, Any]],
    ) -> Result:
        actions = self._selection_actions(search_text, self._create_change_query_action(trigger_keyword, search_text))
        if not bookmarks:
            return self._selection_entry("i18n:selection_press_enter_to_edit", [WoxPreviewListItem(
                title="i18n:no_bookmarks_found", subtitle="i18n:selection_press_enter_to_edit",
                icon=WoxImage.new_svg(LINKDING_ICON_SVG),
            )], actions)

        items = [
            WoxPreviewListItem(
                icon=self._bookmark_icon(bookmark),
                title=bookmark.get("title") or bookmark.get("website_title") or bookmark.get("url", ""),
                subtitle=bookmark.get("url", ""),
                tails=[ResultTail(type=ResultTailType.TEXT, text=f"#{tag}") for tag in bookmark.get("tag_names") or []],
            )
            for bookmark in bookmarks[: self.max_results]
        ]
        found = await self._translate(ctx, "selection_bookmarks_found", count=len(bookmarks))
        hint = await self._translate(ctx, "selection_press_enter_to_expand")
        return self._selection_entry(f"{found} · {hint}", items, actions)

    async def _load_bookmarks(self, search_text: str, limit: int) -> Dict[str, Any]:
        search_text = search_text.strip()
        self._ensure_index_fresh()
        if self._index.ready:
            return self._index.search(search_text, limit)

        cache_key = (search_text, limit)
        cached = self._bookmark_cache.get(cache_key)
        if cached is not None and time.time() - cached[0] < self.BOOKMARK_CACHE_TTL:
            return cached[1]

        encoded_q = urllib.parse.quote(search_text)
        req = self._create_request(f"{self.linkding_url}/api/bookmarks/?q={encoded_q}&limit={limit}")
        version = self._bookmark_cache_version
        resp_data = await asyncio.to_thread(self._fetch_json_http, req)
        if version == self._bookmark_cache_version:
            self._bookmark_cache[cache_key] = (time.time(), resp_data)
        return resp_data

    def _fetch_json_http(self, req: urllib.request.Request) -> Dict[str, Any]:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read()
            headers = getattr(resp, "headers", None)
            if headers and headers.get("Content-Encoding") == "gzip":
                data = gzip.decompress(data)
            return json.loads(data.decode("utf-8"))

    def _error_result(self, error: Exception, generic_title: str) -> Result:
        if isinstance(error, urllib.error.HTTPError):
            if error.code in (401, 403):
                category, title, subtitle = "auth", "i18n:error_auth_failed", "i18n:error_auth_failed_sub"
            else:
                category, title, subtitle = "api", "i18n:error_api", f"HTTP {error.code}: {error.reason}"
        elif isinstance(error, TimeoutError) or (
            isinstance(error, urllib.error.URLError)
            and (isinstance(error.reason, TimeoutError) or "timed out" in str(error.reason).lower())
        ):
            category, title, subtitle = "timeout", "i18n:error_timeout", "i18n:error_timeout_sub"
        elif isinstance(error, urllib.error.URLError):
            category, title, subtitle = "network", "i18n:error_network", str(error.reason)
        else:
            category, title, subtitle = "generic", generic_title, str(error)
        return Result(
            id=f"error:{category}", title=title, sub_title=subtitle,
            icon=WoxImage.new_svg(LINKDING_ICON_SVG),
        )

    async def _translate(self, ctx: Context, key: str, **values: Any) -> str:
        template = await self.api.get_translation(ctx, key) if self.api else f"i18n:{key}"
        return template.format(**values)

    async def _url_preview(
        self, ctx: Context, template_key: str, url: str, tags: List[str], title: str = "",
    ) -> WoxPreview:
        tags_md = " ".join(f"`#{tag}`" for tag in tags) if tags else await self._translate(ctx, "preview_no_tags")
        return WoxPreview(
            preview_type=WoxPreviewType.MARKDOWN,
            preview_data=await self._translate(ctx, template_key, title=title, url=url, tags=tags_md),
        )

    def _create_open_url_action(self, target_url: str):
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            webbrowser.open(target_url)

        return _action

    def _create_copy_url_action(self, target_url: str):
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            if self.api:
                await self.api.copy(ctx, CopyParams(type=CopyType.TEXT, text=target_url))

        return _action

    def _create_change_query_action(self, trigger_keyword: str, search_text: str):
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            if self.api:
                await self.api.change_query(
                    ctx,
                    ChangeQueryParam(
                        query_type=QueryType.INPUT,
                        query_text=f"{trigger_keyword} {search_text}",
                    ),
                )

        return _action

    def _normalize_url(self, token: str) -> Optional[str]:
        if re.match(r"^https?://", token, re.IGNORECASE):
            return token
        if LOCALHOST_REGEX.match(token) or token.startswith("127.0.0.1"):
            if IPV4_REGEX.match(token) or LOCALHOST_REGEX.match(token):
                return f"http://{token}"
        if IPV4_REGEX.match(token) or DOMAIN_REGEX.match(token):
            return f"https://{token}"
        return None

    def _parse_url_and_tags(self, input_text: str) -> tuple[str, List[str]]:
        parts = input_text.strip().split()
        if not parts:
            return "", []

        first = parts[0]
        normalized = self._normalize_url(first)
        if not normalized:
            return "", []

        is_explicit_scheme = bool(re.match(r"^https?://", first, re.IGNORECASE))
        remaining = parts[1:]

        tags: List[str] = []
        for p in remaining:
            if p.startswith("#"):
                if len(p) > 1:
                    tag = p[1:].strip()
                    if tag and tag not in tags:
                        tags.append(tag)
            else:
                if not is_explicit_scheme:
                    return "", []

        return normalized, tags

    async def _handle_url_input(
        self, ctx: Context, search_text: str, is_selection: bool = False
    ) -> QueryResponse:
        layout = QueryLayout(result_preview_width_ratio=0.6) if is_selection else QueryLayout()
        url, tags = self._parse_url_and_tags(search_text)
        if not url:
            return QueryResponse(results=[], layout=layout)

        self._ensure_index_fresh()
        if self._index.ready:
            existing_bookmark = self._index.find_by_url(url)
        else:
            encoded_url = urllib.parse.quote(url, safe="")
            req_url = f"{self.linkding_url}/api/bookmarks/check/?url={encoded_url}"
            req = self._create_request(req_url)

            try:
                check_data = await asyncio.to_thread(self._fetch_json_http, req)
            except Exception as e:
                return QueryResponse(
                    results=[self._error_result(e, "i18n:error_check_bookmark")],
                    layout=layout,
                )

            existing_bookmark = check_data.get("bookmark")
        if existing_bookmark:
            web_search_url = f"{self.linkding_url}/bookmarks?q={urllib.parse.quote(url)}"
            result = self._bookmark_result({**existing_bookmark, "url": url}, web_search_url)
            warning = await self._translate(ctx, "bookmark_already_exists")
            result.sub_title = f"{warning} · {result.sub_title}"
            if is_selection:
                result.preview = await self._url_preview(
                    ctx, "preview_existing_bookmark", url, existing_bookmark.get("tag_names") or [], result.title,
                )
        else:
            tags_str = " ".join(f"#{tag}" for tag in tags)
            result = Result(
                id=f"bookmark:save:{url}",
                title="i18n:prompt_save_bookmark",
                sub_title=f"{url} · {tags_str}" if tags_str else url,
                icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                actions=[
                    ResultAction(
                        name="i18n:action_save_bookmark", icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                        is_default=True, action=self._create_save_bookmark_action(url, tags),
                    ),
                    ResultAction(
                        name="i18n:action_open_url", icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                        action=self._create_open_url_action(url),
                    ),
                ],
            )
            if is_selection:
                result.preview = await self._url_preview(ctx, "preview_save_bookmark", url, tags)
        return QueryResponse(results=[result], layout=layout)

    def _create_save_bookmark_action(self, target_url: str, tags: List[str]):
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            post_url = f"{self.linkding_url}/api/bookmarks/"
            payload = json.dumps({"url": target_url, "tag_names": tags}).encode("utf-8")
            req = self._create_request(
                post_url,
                data=payload,
                method="POST",
                content_type="application/json",
            )
            try:
                created = await asyncio.to_thread(self._fetch_json_http, req)
                self._invalidate_data_caches()
                if self._index.ready and isinstance(created, dict):
                    merged = {
                        **created,
                        "url": created.get("url") or target_url,
                        "tag_names": created.get("tag_names") if created.get("tag_names") is not None else list(tags),
                    }
                    self._index.upsert_local(merged)
                if self.api:
                    msg = await self.api.get_translation(ctx, "notify_bookmark_created")
                    await self.api.notify(ctx, f"{msg}: {target_url}")
            except Exception as e:
                if self.api:
                    msg = await self.api.get_translation(ctx, "notify_bookmark_failed")
                    await self.api.notify(ctx, f"{msg}: {e}")

        return _action

    async def _get_tags(self, ctx: Context) -> List[str]:
        self._ensure_index_fresh()
        if self._index.ready:
            return self._index.get_tags()

        now = time.time()
        if self._tag_cache is not None and (now - self._tag_cache_time) < self.TAG_CACHE_TTL:
            return self._tag_cache

        req_url = f"{self.linkding_url}/api/tags/"
        req = self._create_request(req_url)
        version = self._tag_cache_version
        resp_data = await asyncio.to_thread(self._fetch_json_http, req)
        raw_tags = resp_data.get("results", [])
        tags = [t["name"] for t in raw_tags if isinstance(t, dict) and "name" in t]
        if version == self._tag_cache_version:
            self._tag_cache = tags
            self._tag_cache_time = now
        return tags

    async def _get_cooccurring_tags(self, ctx: Context, raw_prefix: str) -> Dict[str, int]:
        prefix_query = raw_prefix.strip()
        if not prefix_query:
            return {}

        self._ensure_index_fresh()
        if self._index.ready:
            return self._index.cooccurring_tags(prefix_query)

        resp_data = await self._load_bookmarks(prefix_query, 100)
        bookmarks = resp_data.get("results", [])

        tag_counts: Dict[str, int] = {}
        for bm in bookmarks:
            for tag in bm.get("tag_names", []):
                tag_counts[tag] = tag_counts.get(tag, 0) + 1

        return tag_counts

    async def _handle_tag_browsing(
        self,
        ctx: Context,
        query: Query,
        tag_prefix: str,
        selected_tags: Optional[set[str]] = None,
        raw_prefix: str = "",
    ) -> QueryResponse:
        is_cooccurring = bool(raw_prefix.strip())
        tag_counts: Dict[str, int] = {}

        try:
            if is_cooccurring:
                tag_counts = await self._get_cooccurring_tags(ctx, raw_prefix)
                tags = list(tag_counts.keys())
            else:
                tags = await self._get_tags(ctx)
        except Exception as e:
            await self._clear_status(ctx)
            return QueryResponse(
                results=[self._error_result(e, "i18n:error_fetch_tags")],
            )

        selected_lower = {s.lower() for s in selected_tags} if selected_tags else set()
        if tag_prefix:
            prefix_lower = tag_prefix.lower()
            filtered_tags = [
                t for t in tags
                if t.lower().startswith(prefix_lower) and t.lower() not in selected_lower
            ]
        else:
            filtered_tags = [t for t in tags if t.lower() not in selected_lower]

        if is_cooccurring:
            matching_tags = sorted(filtered_tags, key=lambda t: (-tag_counts.get(t, 0), t.lower()))
        else:
            matching_tags = filtered_tags

        await self._show_status(ctx, await self._translate(ctx, "toolbar_tags_found", count=len(matching_tags)))

        if not matching_tags:
            if not is_cooccurring and not tags:
                title = "i18n:no_tags_found"
                sub_title = "i18n:no_tags_found_sub"
            else:
                title = "i18n:no_matching_tags"
                sub_title = f"{raw_prefix}#{tag_prefix}" if is_cooccurring else f"#{tag_prefix}"

            return QueryResponse(
                results=[
                    Result(
                        id="tag:empty",
                        title=title,
                        sub_title=sub_title,
                        icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    )
                ]
            )

        trigger = query.trigger_keyword or "ld"
        results: List[Result] = []
        total_matching = len(matching_tags)
        for index, tag in enumerate(matching_tags[: self.max_results]):
            actions = [
                ResultAction(
                    name="i18n:tag_action_select",
                    icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    is_default=True,
                    prevent_hide_after_action=True,
                    action=self._create_select_tag_action(tag, trigger, raw_prefix),
                ),
            ]
            tails: List[ResultTail] = []
            if is_cooccurring and tag in tag_counts:
                tails.append(
                    ResultTail(
                        type=ResultTailType.TEXT,
                        text=str(tag_counts[tag]),
                        text_category=ResultTailTextCategory.DEFAULT,
                    )
                )

            tag_score = float(tag_counts.get(tag, 0)) if is_cooccurring else float(total_matching - index)

            results.append(
                Result(
                    id=f"tag:{tag}",
                    title=f"#{tag}",
                    sub_title="",
                    icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    tails=tails,
                    score=tag_score,
                    actions=actions,
                )
            )

        return QueryResponse(results=results)

    def _create_select_tag_action(self, tag: str, trigger_keyword: str, raw_prefix: str = ""):
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            if self.api:
                kw = trigger_keyword or "ld"
                await self.api.change_query(
                    ctx,
                    ChangeQueryParam(
                        query_type=QueryType.INPUT,
                        query_text=f"{kw} {raw_prefix}#{tag} ",
                    ),
                )

        return _action


plugin = LinkdingPlugin()


