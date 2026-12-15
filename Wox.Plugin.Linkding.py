# {
#   "Id": "9d7b4e96-a81d-44a3-a75a-bc828cf5668e",
#   "Name": "i18n:plugin_name",
#   "Description": "i18n:plugin_desc",
#   "Author": "Myraxion",
#   "Version": "1.4.0",
#   "MinWoxVersion": "2.5.2",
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
#       "preview_save_bookmark_with_title": "### 🔖 Save bookmark to Linkding\n- **Title**: {title}\n- **URL**: `{url}`\n- **Tags**: {tags}\n> Press Enter to save.",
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
#       "toolbar_bookmarks_found": "{count} bookmarks found",
#       "result_action_save_to_linkding": "Save to Linkding",
#       "result_action_tags_label": "Tags",
#       "result_action_tags_tooltip": "Optional space-separated tags (e.g. dev python)",
#       "result_action_title_label": "Title",
#       "result_action_title_tooltip": "Optional title (leave empty to auto-fetch)",
#       "notify_bookmark_exists": "Bookmark already exists",
#       "tool_search_bookmarks_desc": "Search bookmarks in Linkding by keywords or #tags",
#       "tool_list_tags_desc": "List bookmark tags in Linkding, optionally filtered by prefix",
#       "tool_save_bookmark_desc": "Save a URL to Linkding with optional title and tags (merges tags if URL already exists)",
#       "refinement_status_title": "Status",
#       "refinement_status_all": "All",
#       "refinement_status_unread": "Unread",
#       "refinement_status_archived": "Archived",
#       "refinement_sort_title": "Sort",
#       "refinement_sort_relevance": "Default",
#       "refinement_sort_newest": "Newest",
#       "refinement_sort_oldest": "Oldest",
#       "refinement_sort_title_asc": "Title A-Z",
#       "widget_bookmarks_name": "Linkding Bookmarks",
#       "widget_setting_title_label": "Card Title",
#       "widget_setting_title_tooltip": "Optional custom title (auto-generated when empty)",
#       "widget_setting_filter_label": "Filter Query",
#       "widget_setting_filter_tooltip": "Optional keywords or #tags (e.g. #dev python)",
#       "widget_setting_status_label": "Status",
#       "widget_setting_status_tooltip": "Filter bookmarks by status",
#       "widget_setting_max_items_label": "Max Items",
#       "widget_setting_max_items_tooltip": "Maximum bookmarks to display (1-20, default: 5)",
#       "widget_empty_unconfigured_title": "Linkding Not Configured",
#       "widget_empty_unconfigured_sub": "Configure Linkding URL and API token in plugin settings",
#       "widget_empty_no_bookmarks_title": "No Bookmarks",
#       "widget_empty_no_bookmarks_sub": "No bookmarks match the current filter"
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
#       "preview_save_bookmark_with_title": "### 🔖 保存书签至 Linkding\n- **标题**：{title}\n- **目标网址**：`{url}`\n- **标签**：{tags}\n> 按 Enter 立即保存",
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
#       "toolbar_bookmarks_found": "共 {count} 个书签",
#       "result_action_save_to_linkding": "保存到 Linkding",
#       "result_action_tags_label": "标签",
#       "result_action_tags_tooltip": "可选，空格分隔的标签（如 dev python）",
#       "result_action_title_label": "标题",
#       "result_action_title_tooltip": "可选，留空则由 Linkding 自动抓取",
#       "notify_bookmark_exists": "书签已存在",
#       "tool_search_bookmarks_desc": "按关键词或 #标签 搜索 Linkding 中的书签",
#       "tool_list_tags_desc": "列出 Linkding 中的书签标签，支持按前缀过滤",
#       "tool_save_bookmark_desc": "将 URL 保存到 Linkding，支持可选标题和标签（若已存在则合并标签）",
#       "refinement_status_title": "状态",
#       "refinement_status_all": "全部",
#       "refinement_status_unread": "未读",
#       "refinement_status_archived": "已归档",
#       "refinement_sort_title": "排序",
#       "refinement_sort_relevance": "默认",
#       "refinement_sort_newest": "最新添加",
#       "refinement_sort_oldest": "最早添加",
#       "refinement_sort_title_asc": "标题 A-Z",
#       "widget_bookmarks_name": "Linkding 书签",
#       "widget_setting_title_label": "卡片标题",
#       "widget_setting_title_tooltip": "可选自定义标题（留空则自动生成）",
#       "widget_setting_filter_label": "筛选条件",
#       "widget_setting_filter_tooltip": "可选关键词或 #标签（如 #dev python）",
#       "widget_setting_status_label": "书签状态",
#       "widget_setting_status_tooltip": "按书签状态筛选",
#       "widget_setting_max_items_label": "显示条数",
#       "widget_setting_max_items_tooltip": "最多显示的书签条数（1-20，默认：5）",
#       "widget_empty_unconfigured_title": "尚未配置 Linkding",
#       "widget_empty_unconfigured_sub": "请在插件设置中配置 Linkding 地址和 API Token",
#       "widget_empty_no_bookmarks_title": "暂无书签",
#       "widget_empty_no_bookmarks_sub": "当前筛选条件下没有匹配的书签"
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
#       "Type": "password",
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
#   },
#   "Widgets": [
#     {
#       "Id": "bookmarks-list",
#       "Name": "i18n:widget_bookmarks_name",
#       "Template": "list",
#       "Title": "i18n:widget_bookmarks_name",
#       "RefreshIntervalSeconds": 300,
#       "SettingDefinitions": [
#         {
#           "Type": "textbox",
#           "Value": {
#             "Key": "title",
#             "Label": "i18n:widget_setting_title_label",
#             "DefaultValue": "",
#             "Tooltip": "i18n:widget_setting_title_tooltip"
#           },
#           "IsPlatformSpecific": false
#         },
#         {
#           "Type": "textbox",
#           "Value": {
#             "Key": "filter_query",
#             "Label": "i18n:widget_setting_filter_label",
#             "DefaultValue": "",
#             "Tooltip": "i18n:widget_setting_filter_tooltip"
#           },
#           "IsPlatformSpecific": false
#         },
#         {
#           "Type": "select",
#           "Value": {
#             "Key": "status",
#             "Label": "i18n:widget_setting_status_label",
#             "DefaultValue": "all",
#             "Tooltip": "i18n:widget_setting_status_tooltip",
#             "IsMulti": false,
#             "Options": [
#               { "Label": "i18n:refinement_status_all", "Value": "all" },
#               { "Label": "i18n:refinement_status_unread", "Value": "unread" },
#               { "Label": "i18n:refinement_status_archived", "Value": "archived" }
#             ]
#           },
#           "IsPlatformSpecific": false
#         },
#         {
#           "Type": "textbox",
#           "Value": {
#             "Key": "max_items",
#             "Label": "i18n:widget_setting_max_items_label",
#             "DefaultValue": "5",
#             "Tooltip": "i18n:widget_setting_max_items_tooltip",
#             "Validators": [
#               {
#                 "Type": "is_number",
#                 "Value": {
#                   "IsInteger": true,
#                   "IsFloat": false
#                 }
#               }
#             ]
#           },
#           "IsPlatformSpecific": false
#         }
#       ]
#     }
#   ]
# }

"""
Wox Linkding Plugin

Single-file Python SDK plugin integrating Wox launcher with Linkding.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Awaitable, Callable
import asyncio
import base64
import gzip
import http.client
import json
import logging
import os
import re
import sys
import threading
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
    InvokePluginToolHandlerOption,
    InvokePluginToolHandlerResult,
    Plugin,
    PluginInitParams,
    PluginToolAnnotations,
    PluginToolDescriptor,
    PluginToolError,
    PublicAPI,
    Query,
    QueryLayout,
    QueryRefinement,
    QueryRefinementOption,
    QueryRefinementType,
    QueryResponse,
    QueryResultPayload,
    QueryResultRestore,
    QueryType,
    RegisterPluginToolOption,
    RegisterResultActionOption,
    RestoreQueryResultRequest,
    Result,
    ResultAction,
    ResultActionDescriptor,
    ResultActionMatcher,
    ResultFormActionContext,
    ResultPayloadType,
    ResultTail,
    ResultTailTextCategory,
    ResultTailType,
    SelectionType,
    ShowToastMsgOption,
    ToastMsgAction,
    ToastMsgActionContext,
    ToolbarMsg,
    UpdatableResult,
    WoxImage,
    WoxImageType,
    WoxPreview,
    WoxPreviewListData,
    WoxPreviewListItem,
    WoxPreviewType,
    create_textbox_setting,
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

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Wox.Plugin.Linkding/1.4.0"

REFINEMENT_STATUS_VALUES = ("all", "unread", "archived")
REFINEMENT_SORT_VALUES = ("relevance", "newest", "oldest", "title")


def _refinement_hotkey(key: str) -> str:
    modifier = "cmd" if sys.platform == "darwin" else "ctrl"
    return f"{modifier}+shift+{key}"

_logger = logging.getLogger(__name__)
_ActionCallback = Callable[[Context, ActionContext], Awaitable[None]]

SCHEME_REGEX = re.compile(r"^https?://", re.IGNORECASE)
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


@dataclass(frozen=True, slots=True)
class _EmptyIntent:
    is_selection: bool


@dataclass(frozen=True, slots=True)
class _SaveUrlIntent:
    url: str
    tags: list[str]
    is_selection: bool
    title: str = ""


@dataclass(frozen=True, slots=True)
class _TagBrowseIntent:
    tag_prefix: str
    selected_tags: set[str]
    raw_prefix: str


@dataclass(frozen=True, slots=True)
class _SelectionSearchIntent:
    search_text: str


@dataclass(frozen=True, slots=True)
class _SearchIntent:
    search_text: str


_QueryIntent = (
    _EmptyIntent
    | _SaveUrlIntent
    | _TagBrowseIntent
    | _SelectionSearchIntent
    | _SearchIntent
)


def _normalize_url(token: str) -> str | None:
    if SCHEME_REGEX.match(token):
        return token
    if LOCALHOST_REGEX.match(token):
        return f"http://{token}"
    if IPV4_REGEX.match(token):
        return f"http://{token}" if token.startswith("127.0.0.1") else f"https://{token}"
    if DOMAIN_REGEX.match(token):
        return f"https://{token}"
    return None


def _parse_url_and_tags(input_text: str) -> tuple[str, list[str], str]:
    parts = input_text.strip().split()
    if not parts:
        return "", [], ""

    first = parts[0]
    normalized = _normalize_url(first)
    if not normalized:
        return "", [], ""

    is_explicit_scheme = bool(SCHEME_REGEX.match(first))
    tags: list[str] = []
    title_parts: list[str] = []
    for p in parts[1:]:
        if p.startswith("#"):
            if len(p) > 1:
                tag = p[1:].strip()
                if tag and tag not in tags:
                    tags.append(tag)
        elif is_explicit_scheme:
            title_parts.append(p)
        else:
            return "", [], ""

    return normalized, tags, " ".join(title_parts)


def _parse_query_intent(query: Query) -> _QueryIntent:
    """Classify a raw Wox Query into a typed intent per ADR-0002."""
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
        return _EmptyIntent(is_selection=is_selection)

    url, tags, title = _parse_url_and_tags(search_text)
    if url:
        return _SaveUrlIntent(url=url, tags=tags, is_selection=is_selection, title=title)

    if not is_selection:
        tokens = raw_search.split()
        if search_text == "#":
            return _TagBrowseIntent(tag_prefix="", selected_tags=set(), raw_prefix="")
        if not raw_search.endswith(" ") and tokens and tokens[-1].startswith("#"):
            last_hash_idx = raw_search.rfind("#")
            raw_prefix = raw_search[:last_hash_idx]
            return _TagBrowseIntent(
                tag_prefix=tokens[-1][1:],
                selected_tags=set(re.findall(r"#([^\s#]+)", raw_prefix)),
                raw_prefix=raw_prefix,
            )

    if is_selection:
        return _SelectionSearchIntent(search_text=search_text)
    return _SearchIntent(search_text=search_text)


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
ACTION_ADD_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
    'fill="none" stroke="var(--wox-theme-icon-color)" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>'
)
ACTION_COPY_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
    'fill="none" stroke="var(--wox-theme-icon-color)" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<rect x="8" y="8" width="12" height="12" rx="2"/>'
    '<path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>'
)


class _FaviconCache:
    """Download, deduplicate, and cache bookmark favicons with TTL and size cap."""

    MAX_FAVICON_BYTES: int = 256 * 1024

    def __init__(self, ttl: float = 300.0, max_size: int = 512) -> None:
        self._ttl = ttl
        self._max_size = max_size
        self._cache: dict[str, tuple[float, WoxImage | None]] = {}
        self._downloads: dict[str, asyncio.Task[WoxImage | None]] = {}

    def clear(self) -> None:
        self._cache.clear()
        for task in self._downloads.values():
            task.cancel()
        self._downloads.clear()

    def get_cached(self, url: str) -> tuple[bool, WoxImage | None]:
        cached = self._cache.get(url)
        if cached is not None and (time.time() - cached[0]) < self._ttl:
            return True, cached[1]
        return False, None

    async def fetch(self, url: str) -> WoxImage | None:
        fresh, image = self.get_cached(url)
        if fresh:
            return image
        task = self._downloads.get(url)
        if task is None:
            task = asyncio.create_task(self._download(url))
            self._downloads[url] = task
        return await asyncio.shield(task)

    def _put_cache(self, url: str, image: WoxImage | None) -> None:
        self._cache.pop(url, None)
        self._cache[url] = (time.time(), image)
        while len(self._cache) > self._max_size:
            self._cache.pop(next(iter(self._cache)))

    async def _download(self, url: str) -> WoxImage | None:
        try:
            image = await asyncio.to_thread(self._fetch_http, url)
            self._put_cache(url, image)
            return image
        finally:
            if self._downloads.get(url) is asyncio.current_task():
                self._downloads.pop(url, None)

    @classmethod
    def _fetch_http(cls, url: str) -> WoxImage | None:
        # Favicons are static resources, not API calls. In particular, never send
        # the API token to a favicon URL or its redirects.
        request = urllib.request.Request(url, headers={"Accept": "image/*", "User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                mime = response.headers.get_content_type()
                if not mime.startswith("image/"):
                    return None
                data = response.read(cls.MAX_FAVICON_BYTES + 1)
            if not data or len(data) > cls.MAX_FAVICON_BYTES:
                return None
            if mime == "image/svg+xml":
                return WoxImage.new_svg(data.decode("utf-8"))
            encoded = base64.b64encode(data).decode("ascii")
            return WoxImage.new_base64(f"data:{mime};base64,{encoded}")
        except (OSError, ValueError, http.client.HTTPException):
            return None


class _QueryPublication:
    """Own one query's publication lifetime, icon patching, and pending expansion."""

    def __init__(self, api: PublicAPI, ctx: Context, favicons: _FaviconCache) -> None:
        self._api = api
        self._ctx = ctx
        self._favicons = favicons
        self._active = True
        self._selection: asyncio.Task[Result | None] | None = None
        self._icon_tasks: set[asyncio.Task[None]] = set()

    def close(self) -> None:
        self._active = False
        if self._selection and not self._selection.done():
            self._selection.cancel()
        for task in tuple(self._icon_tasks):
            if not task.done():
                task.cancel()

    def prepare(self, results: list[Result]) -> None:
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
            pending: list[tuple[WoxImage, str]] = []
            preview_changed = False
            for icon in icons:
                if icon.image_type != WoxImageType.URL:
                    continue
                url = icon.image_data
                fresh, cached = self._favicons.get_cached(url)
                replacement = (cached if fresh else None) or WoxImage.new_svg(LINKDING_ICON_SVG)
                icon.image_type, icon.image_data = replacement.image_type, replacement.image_data
                if icon is not result.icon:
                    preview_changed = True
                if not fresh:
                    pending.append((icon, url))
            if preview_data and preview_changed:
                result.preview.preview_data = preview_data.to_json()
            if pending and self._active:
                task = asyncio.create_task(self._refresh_icons(result, preview_data, pending))
                self._icon_tasks.add(task)
                task.add_done_callback(self._icon_tasks.discard)

    def start_selection(
        self, load: Callable[[], Awaitable[Result]],
    ) -> _ActionCallback:
        self._selection = asyncio.create_task(self._publish_selection(load))
        return self._expand_when_ready

    async def wait_for_icons(self) -> None:
        if self._icon_tasks:
            await asyncio.gather(*tuple(self._icon_tasks), return_exceptions=True)

    async def _publish_selection(self, load: Callable[[], Awaitable[Result]]) -> Result | None:
        result = await load()
        if not self._active:
            return None
        self.prepare([result])
        updated = await self._update(UpdatableResult(
            id=result.id, sub_title=result.sub_title, preview=result.preview,
            actions=result.actions,
        ))
        return result if updated else None

    async def _refresh_icons(
        self, result: Result, preview_data: WoxPreviewListData | None,
        pending: list[tuple[WoxImage, str]],
    ) -> None:
        images = await asyncio.gather(*(self._favicons.fetch(url) for _, url in pending))
        if self._selection is not None and await self._selection_result() is None:
            return
        if not self._active:
            return
        # Keep the initial preview unchanged until its content is accepted.
        changed = False
        for (icon, _), image in zip(pending, images):
            if image:
                icon.image_type, icon.image_data = image.image_type, image.image_data
                changed = True
        if not changed:
            return
        if preview_data:
            result.preview.preview_data = preview_data.to_json()
        await self._update(UpdatableResult(
            id=result.id,
            icon=result.icon if any(icon is result.icon for icon, _ in pending) else None,
            preview=result.preview if preview_data else None,
        ))

    async def _selection_result(self) -> Result | None:
        if self._selection is None:
            return None
        try:
            return await asyncio.shield(self._selection)
        except asyncio.CancelledError:
            return None

    async def _expand_when_ready(self, ctx: Context, action_ctx: ActionContext) -> None:
        result = await self._selection_result()
        if not result or not result.actions or not self._active:
            return
        if not await self._api.is_visible(ctx) or not self._active:
            return
        action = result.actions[0].action
        if action:
            await action(ctx, action_ctx)

    async def _update(self, update: UpdatableResult) -> bool:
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
        "unread",
        "title_lower",
        "url_lower",
        "extra_lower",
    )

    def __init__(self, bookmark: dict[str, Any]) -> None:
        self.bm_id: Any = bookmark.get("id")
        self.url: str = bookmark.get("url") or ""
        self.title: str = bookmark.get("title") or bookmark.get("website_title") or ""
        self.favicon_url: str = bookmark.get("favicon_url") or ""
        raw_tags = bookmark.get("tag_names") or []
        self.tag_names: tuple[str, ...] = tuple(sys.intern(t) for t in raw_tags if t)
        self.date_added: str = bookmark.get("date_added") or ""
        self.date_modified: str = bookmark.get("date_modified") or ""
        self.unread: bool = bool(bookmark.get("unread", False))
        self.title_lower: str = self.title.lower()
        self.url_lower: str = self.url.lower()
        desc = bookmark.get("description") or bookmark.get("website_description") or ""
        notes = bookmark.get("notes") or ""
        parts = [p for p in (desc.lower(), notes.lower(), " ".join(t.lower() for t in self.tag_names)) if p]
        self.extra_lower: str = "\n".join(parts)

    def matches_term(self, term: str) -> bool:
        return term in self.title_lower or term in self.url_lower or term in self.extra_lower

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "url": self.url,
            "title": self.title,
            "tag_names": list(self.tag_names),
        }
        if self.bm_id is not None:
            data["id"] = self.bm_id
        if self.favicon_url:
            data["favicon_url"] = self.favicon_url
        return data

    def to_cache_dict(self) -> dict[str, Any]:
        data = self.to_dict()
        if self.date_added:
            data["date_added"] = self.date_added
        if self.date_modified:
            data["date_modified"] = self.date_modified
        if self.unread:
            data["unread"] = True
        if self.extra_lower:
            data["extra_lower"] = self.extra_lower
        return data

    @classmethod
    def from_cache_dict(cls, data: dict[str, Any]) -> "_IndexedBookmark":
        obj = cls.__new__(cls)
        obj.bm_id = data.get("id")
        obj.url = data.get("url") or ""
        obj.title = data.get("title") or ""
        obj.favicon_url = data.get("favicon_url") or ""
        raw_tags = data.get("tag_names") or []
        obj.tag_names = tuple(sys.intern(t) for t in raw_tags if t)
        obj.date_added = data.get("date_added") or ""
        obj.date_modified = data.get("date_modified") or ""
        obj.unread = bool(data.get("unread", False))
        obj.title_lower = obj.title.lower()
        obj.url_lower = obj.url.lower()
        obj.extra_lower = data.get("extra_lower") or ""
        return obj


class _BookmarkStore:
    """Unified bookmark & tag store combining a background-synced local index with cached remote fallback."""

    INDEX_PAGE_SIZE: int = 500
    INDEX_SYNC_TTL: float = 300.0
    INDEX_SYNC_RETRY_COOLDOWN: float = 30.0
    INDEX_FULL_SYNC_TTL: float = 1800.0
    TAG_CACHE_TTL: float = 300.0
    BOOKMARK_CACHE_TTL: float = 30.0
    BOOKMARK_CACHE_MAX_SIZE: int = 128

    CACHE_FILENAME: str = "bookmark_index.json"
    CACHE_SCHEMA_VERSION: int = 2

    def __init__(self, *, auto_sync: bool = True) -> None:
        self._auto_sync: bool = auto_sync
        self._cache_dir: str = ""
        self._disk_cache_lock: threading.Lock = threading.Lock()
        self._disk_cache_version: int = 0
        self._url: str = ""
        self._token: str = ""
        self._by_key: dict[Any, _IndexedBookmark] = {}
        self._entries: list[_IndexedBookmark] = []
        self._tag_to_indices: dict[str, list[int]] = {}
        self._all_tags: list[str] = []
        self._by_url: dict[str, _IndexedBookmark] = {}
        self._ready: bool = False
        self._last_sync_time: float = 0.0
        self._last_sync_attempt_time: float = 0.0
        self._last_full_sync_time: float = 0.0
        self._last_modified_iso: str = ""
        self._index_version: int = 0
        self._sync_task: asyncio.Task[bool] | None = None
        self._tag_cache: list[str] | None = None
        self._tag_cache_time: float = 0.0
        self._tag_cache_version: int = 0
        self._bookmark_cache: dict[tuple[str, int, str], tuple[float, dict[str, Any]]] = {}
        self._bookmark_cache_version: int = 0

    def set_cache_dir(self, cache_dir: str) -> None:
        self._cache_dir = cache_dir.strip() if cache_dir else ""

    def _cache_file_path(self) -> Path | None:
        if not self._cache_dir:
            return None
        return Path(self._cache_dir) / self.CACHE_FILENAME

    def clear_disk_cache(self) -> None:
        with self._disk_cache_lock:
            self._disk_cache_version += 1
            path = self._cache_file_path()
            if path is None:
                return
            try:
                path.unlink(missing_ok=True)
            except OSError as exc:
                _logger.debug("Failed to remove local index cache: %s", exc)

    def _load_disk_cache(self, expected_url: str) -> bool:
        path = self._cache_file_path()
        if path is None or not path.is_file():
            return False
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            _logger.debug("Failed to read local index cache: %s", exc)
            return False
        if not isinstance(raw, dict):
            return False
        if raw.get("version") != self.CACHE_SCHEMA_VERSION or raw.get("linkding_url") != expected_url:
            return False
        bookmarks_data = raw.get("bookmarks")
        if not isinstance(bookmarks_data, list):
            return False

        entries_by_key: dict[Any, _IndexedBookmark] = {}
        for item in bookmarks_data:
            if not isinstance(item, dict):
                continue
            entry = _IndexedBookmark.from_cache_dict(item)
            key = ("id", entry.bm_id) if entry.bm_id is not None else ("url", entry.url)
            entries_by_key[key] = entry

        entries, tag_to_indices, all_tags, by_url, max_modified = self._build_state(entries_by_key)
        self._by_key = entries_by_key
        self._entries = entries
        self._tag_to_indices = tag_to_indices
        self._all_tags = all_tags
        self._by_url = by_url
        self._ready = True
        self._last_sync_time = float(raw.get("last_sync_time") or 0.0)
        self._last_full_sync_time = float(raw.get("last_full_sync_time") or 0.0)
        self._last_modified_iso = str(raw.get("last_modified_iso") or max_modified or "")
        return True

    def _build_cache_payload(self) -> dict[str, Any]:
        return {
            "version": self.CACHE_SCHEMA_VERSION,
            "linkding_url": self._url,
            "last_sync_time": self._last_sync_time,
            "last_full_sync_time": self._last_full_sync_time,
            "last_modified_iso": self._last_modified_iso,
            "bookmarks": [entry.to_cache_dict() for entry in self._entries],
        }

    async def _persist_disk_cache(self) -> None:
        if not self._cache_dir:
            return
        with self._disk_cache_lock:
            self._disk_cache_version += 1
            version = self._disk_cache_version
        payload = self._build_cache_payload()
        await asyncio.to_thread(self._write_cache_file, payload, version)

    def _write_cache_file(self, payload: dict[str, Any], expected_version: int) -> None:
        serialized = json.dumps(payload, ensure_ascii=False)
        with self._disk_cache_lock:
            if expected_version != self._disk_cache_version:
                return
            path = self._cache_file_path()
            if path is None:
                return
            tmp_path = path.with_suffix(".tmp")
            try:
                path.parent.mkdir(parents=True, exist_ok=True)
                tmp_path.write_text(serialized, encoding="utf-8")
                os.replace(tmp_path, path)
            except OSError as exc:
                _logger.debug("Failed to write local index cache: %s", exc)
                try:
                    tmp_path.unlink(missing_ok=True)
                except OSError:
                    pass

    def configure(self, url: str, token: str, *, trigger_sync: bool = False) -> None:
        self._invalidate_data_caches(include_tags=True)
        self._invalidate_index()
        self._url = url
        self._token = token
        loaded = bool(url and token and self._load_disk_cache(url))
        if trigger_sync and self._auto_sync:
            self._schedule_sync(force_full=not loaded)

    def invalidate_search_cache(self) -> None:
        self._invalidate_data_caches(include_tags=False)

    async def sync(self, *, force_full: bool = False) -> bool:
        url = self._url
        token = self._token
        if not url or not token:
            return False
        version = self._index_version
        now = time.time()
        is_full = force_full or self._needs_full_sync(now)

        if is_full:
            start_url = f"{url}/api/bookmarks/?limit={self.INDEX_PAGE_SIZE}&offset=0"
            base_by_key: dict[Any, _IndexedBookmark] = {}
        else:
            since = urllib.parse.quote(self._last_modified_iso, safe="")
            start_url = f"{url}/api/bookmarks/?modified_since={since}&limit={self.INDEX_PAGE_SIZE}"
            base_by_key = dict(self._by_key)

        try:
            state = await asyncio.to_thread(self._sync_worker, start_url, base_by_key, token)
        except Exception as exc:
            _logger.debug("Background bookmark index sync failed: %s", exc)
            if version == self._index_version:
                self._last_sync_attempt_time = time.time()
            return False

        if version != self._index_version:
            return False

        entries_by_key, entries, tag_to_indices, all_tags, by_url, max_modified = state
        sync_time = time.time()
        self._by_key = entries_by_key
        self._entries = entries
        self._tag_to_indices = tag_to_indices
        self._all_tags = all_tags
        self._by_url = by_url
        self._ready = True
        self._last_sync_time = sync_time
        self._last_sync_attempt_time = sync_time
        if is_full:
            self._last_full_sync_time = sync_time
        self._last_modified_iso = max_modified or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        await self._persist_disk_cache()
        return True

    async def wait_for_sync(self) -> bool | None:
        if self._sync_task is None:
            return None
        return await self._sync_task

    @staticmethod
    def _uses_remote_query_syntax(query: str) -> bool:
        if '"' in query:
            return True
        return any(tok.startswith("!") and len(tok) > 1 for tok in query.split())

    @staticmethod
    def _sort_remote_bookmarks(resp_data: dict[str, Any], sort_by: str) -> dict[str, Any]:
        if sort_by == "relevance":
            return resp_data
        raw_results: list[dict[str, Any]] = list(resp_data.get("results", []))
        if sort_by == "newest":
            raw_results.sort(key=lambda b: (b.get("date_added") or "", b.get("id") or 0), reverse=True)
        elif sort_by == "oldest":
            raw_results.sort(key=lambda b: (b.get("date_added") or "", b.get("id") or 0))
        elif sort_by == "title":
            raw_results.sort(
                key=lambda b: (
                    (b.get("title") or b.get("website_title") or b.get("url") or "").lower(),
                    b.get("id") or 0,
                )
            )
        return {**resp_data, "results": raw_results}

    async def search_bookmarks(
        self,
        search_text: str,
        limit: int,
        *,
        status: str = "all",
        sort_by: str = "relevance",
    ) -> dict[str, Any]:
        search_text = search_text.strip()
        self._ensure_index_fresh()
        if status != "archived" and self._ready and not self._uses_remote_query_syntax(search_text):
            return self._search_local(search_text, limit, status=status, sort_by=sort_by)

        cache_key = (search_text, limit, status)
        cached = self._bookmark_cache.get(cache_key)
        if cached is not None and time.time() - cached[0] < self.BOOKMARK_CACHE_TTL:
            return self._sort_remote_bookmarks(cached[1], sort_by)

        if status == "archived":
            encoded_q = urllib.parse.quote(search_text)
            endpoint = f"{self._url}/api/bookmarks/archived/?q={encoded_q}&limit={limit}"
        elif status == "unread":
            effective_q = (
                search_text
                if "!unread" in search_text.lower().split()
                else f"{search_text} !unread".strip()
            )
            encoded_q = urllib.parse.quote(effective_q)
            endpoint = f"{self._url}/api/bookmarks/?q={encoded_q}&limit={limit}"
        else:
            encoded_q = urllib.parse.quote(search_text)
            endpoint = f"{self._url}/api/bookmarks/?q={encoded_q}&limit={limit}"

        req = self._create_request(endpoint)
        version = self._bookmark_cache_version
        resp_data = await asyncio.to_thread(self._fetch_json_http, req)
        if version == self._bookmark_cache_version:
            self._bookmark_cache.pop(cache_key, None)
            self._bookmark_cache[cache_key] = (time.time(), resp_data)
            while len(self._bookmark_cache) > self.BOOKMARK_CACHE_MAX_SIZE:
                self._bookmark_cache.pop(next(iter(self._bookmark_cache)))
        return self._sort_remote_bookmarks(resp_data, sort_by)

    async def get_tags(self) -> list[str]:
        self._ensure_index_fresh()
        if self._ready:
            return list(self._all_tags)

        now = time.time()
        if self._tag_cache is not None and (now - self._tag_cache_time) < self.TAG_CACHE_TTL:
            return self._tag_cache

        req = self._create_request(f"{self._url}/api/tags/")
        version = self._tag_cache_version
        resp_data = await asyncio.to_thread(self._fetch_json_http, req)
        tags = [t["name"] for t in resp_data.get("results", [])]
        if version == self._tag_cache_version:
            self._tag_cache = tags
            self._tag_cache_time = time.time()
        return tags

    async def get_cooccurring_tags(self, prefix_query: str) -> dict[str, int]:
        prefix_query = prefix_query.strip()
        self._ensure_index_fresh()
        if self._ready and not self._uses_remote_query_syntax(prefix_query):
            return self._cooccurring_tags_local(prefix_query)

        resp_data = await self.search_bookmarks(prefix_query, 100)
        tag_counts: dict[str, int] = {}
        for bm in resp_data.get("results", []):
            for tag in bm.get("tag_names", []):
                tag_counts[tag] = tag_counts.get(tag, 0) + 1
        return tag_counts

    async def find_bookmark_by_url(self, url: str) -> dict[str, Any] | None:
        self._ensure_index_fresh()
        if self._ready:
            return self._find_by_url_local(url)

        encoded_url = urllib.parse.quote(url, safe="")
        req = self._create_request(f"{self._url}/api/bookmarks/check/?url={encoded_url}")
        check_data = await asyncio.to_thread(self._fetch_json_http, req)
        return check_data.get("bookmark")

    async def find_bookmark_by_id(self, bm_id: int) -> dict[str, Any] | None:
        self._ensure_index_fresh()
        if self._ready:
            hit = self._by_key.get(("id", bm_id))
            if hit is not None:
                return hit.to_dict()

        req = self._create_request(f"{self._url}/api/bookmarks/{bm_id}/")
        try:
            return await asyncio.to_thread(self._fetch_json_http, req)
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            raise

    async def save_bookmark(self, url: str, tags: list[str], title: str = "") -> dict[str, Any]:
        body: dict[str, Any] = {"url": url, "tag_names": tags}
        if title:
            body["title"] = title
        payload = json.dumps(body).encode("utf-8")
        req = self._create_request(
            f"{self._url}/api/bookmarks/",
            data=payload,
            method="POST",
            content_type="application/json",
        )
        created = await asyncio.to_thread(self._fetch_json_http, req)
        self._invalidate_data_caches(include_tags=True)
        if self._ready:
            merged = {
                **created,
                "url": created.get("url") or url,
                "title": created.get("title") or title,
                "tag_names": created.get("tag_names") if created.get("tag_names") is not None else list(tags),
            }
            self._upsert_local(merged)
            await self._persist_disk_cache()
        return created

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
        with self._disk_cache_lock:
            self._disk_cache_version += 1
        if self._sync_task and not self._sync_task.done():
            self._sync_task.cancel()
        self._sync_task = None
        self._by_key.clear()
        self._entries.clear()
        self._tag_to_indices.clear()
        self._all_tags.clear()
        self._by_url.clear()
        self._ready = False
        self._last_sync_time = 0.0
        self._last_sync_attempt_time = 0.0
        self._last_full_sync_time = 0.0
        self._last_modified_iso = ""

    def _schedule_sync(self, *, force_full: bool = False) -> asyncio.Task[bool] | None:
        if not self._url or not self._token:
            return None
        if self._sync_task and not self._sync_task.done():
            if not force_full:
                return self._sync_task
            self._sync_task.cancel()
        task = asyncio.create_task(self.sync(force_full=force_full))
        self._sync_task = task
        return task

    def _ensure_index_fresh(self) -> None:
        if not self._auto_sync:
            return
        now = time.time()
        if (now - self._last_sync_attempt_time) < self.INDEX_SYNC_RETRY_COOLDOWN:
            return
        if not self._ready or (now - self._last_sync_time) >= self.INDEX_SYNC_TTL:
            self._schedule_sync()

    def _needs_full_sync(self, now: float) -> bool:
        return not self._ready or not self._last_modified_iso or (now - self._last_full_sync_time) >= self.INDEX_FULL_SYNC_TTL

    def _create_request(
        self,
        url: str,
        data: bytes | None = None,
        method: str | None = None,
        content_type: str | None = None,
        api_token: str | None = None,
    ) -> urllib.request.Request:
        token = self._token if api_token is None else api_token
        headers = {
            "Authorization": f"Token {token}",
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "User-Agent": USER_AGENT,
        }
        if content_type:
            headers["Content-Type"] = content_type
        if method:
            return urllib.request.Request(url, data=data, headers=headers, method=method)
        return urllib.request.Request(url, data=data, headers=headers)

    @staticmethod
    def _fetch_json_http(req: urllib.request.Request) -> dict[str, Any]:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read()
            if resp.headers.get("Content-Encoding") == "gzip":
                data = gzip.decompress(data)
            return json.loads(data.decode("utf-8"))

    @staticmethod
    def _resolve_next_url(base_url: str, raw_next: Any) -> str | None:
        if not isinstance(raw_next, str) or not raw_next:
            return None
        base = urllib.parse.urlsplit(base_url)
        joined = urllib.parse.urlsplit(urllib.parse.urljoin(base_url, raw_next))
        if joined.netloc.lower() != base.netloc.lower():
            raise ValueError("Refusing cross-origin pagination URL")
        # Keep the configured scheme and host (handles reverse-proxy http:// downgrade and relative paths).
        return urllib.parse.urlunsplit((base.scheme, base.netloc, joined.path, joined.query, ""))

    def _sync_worker(
        self, start_url: str, base_by_key: dict[Any, _IndexedBookmark], api_token: str,
    ) -> tuple[dict[Any, _IndexedBookmark], list[_IndexedBookmark], dict[str, list[int]], list[str], dict[str, _IndexedBookmark], str]:
        next_url: str | None = start_url
        while next_url:
            req = self._create_request(next_url, api_token=api_token)
            resp_data = self._fetch_json_http(req)
            for bm in resp_data.get("results", []):
                base_by_key[self._bookmark_key(bm)] = _IndexedBookmark(bm)
            next_url = self._resolve_next_url(start_url, resp_data.get("next"))
        entries, tag_to_indices, all_tags, by_url, max_modified = self._build_state(base_by_key)
        return base_by_key, entries, tag_to_indices, all_tags, by_url, max_modified

    @staticmethod
    def _bookmark_key(bm: dict[str, Any]) -> Any:
        bm_id = bm.get("id")
        return ("id", bm_id) if bm_id is not None else ("url", bm.get("url", ""))

    @classmethod
    def _build_state(
        cls, entries_by_key: dict[Any, _IndexedBookmark],
    ) -> tuple[list[_IndexedBookmark], dict[str, list[int]], list[str], dict[str, _IndexedBookmark], str]:
        entries = sorted(
            entries_by_key.values(),
            key=lambda e: (e.date_added, e.bm_id or 0),
            reverse=True,
        )
        tag_to_indices: dict[str, list[int]] = {}
        tag_display: dict[str, str] = {}
        by_url: dict[str, _IndexedBookmark] = {}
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

    def _upsert_local(self, bookmark: dict[str, Any]) -> None:
        # Optimistically update local entries without advancing the server sync watermark.
        updated = dict(self._by_key)
        updated[self._bookmark_key(bookmark)] = _IndexedBookmark(bookmark)
        entries, tag_to_indices, all_tags, by_url, _ = self._build_state(updated)
        self._by_key = updated
        self._entries = entries
        self._tag_to_indices = tag_to_indices
        self._all_tags = all_tags
        self._by_url = by_url

    @staticmethod
    def _parse_query(query: str) -> tuple[list[str], list[str]]:
        required_tags: list[str] = []
        text_terms: list[str] = []
        for tok in query.strip().split():
            if tok.startswith("#") and len(tok) > 1:
                required_tags.append(tok[1:].lower())
            else:
                text_terms.append(tok.lower())
        return required_tags, text_terms

    def _candidate_indices(self, required_tags: list[str]) -> list[int] | None:
        if not required_tags:
            return None
        posting_lists: list[list[int]] = []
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

    def _search_local(
        self,
        query: str,
        limit: int,
        *,
        status: str = "all",
        sort_by: str = "relevance",
    ) -> dict[str, Any]:
        required_tags, text_terms = self._parse_query(query)
        candidate_indices = self._candidate_indices(required_tags)
        entries = self._entries
        candidates = entries if candidate_indices is None else [entries[i] for i in candidate_indices]
        if status == "unread":
            candidates = [e for e in candidates if e.unread]

        if not text_terms:
            matched = candidates
            total = len(matched)
            if sort_by == "oldest":
                ordered = sorted(matched, key=lambda e: (e.date_added, e.bm_id or 0))[:limit]
            elif sort_by == "title":
                ordered = sorted(matched, key=lambda e: ((e.title or e.url).lower(), e.bm_id or 0))[:limit]
            else:
                ordered = matched[:limit]
            return {"count": total, "results": [e.to_dict() for e in ordered]}

        if sort_by != "relevance":
            matched = [e for e in candidates if all(e.matches_term(term) for term in text_terms)]
            total = len(matched)
            if sort_by == "oldest":
                ordered = sorted(matched, key=lambda e: (e.date_added, e.bm_id or 0))[:limit]
            elif sort_by == "title":
                ordered = sorted(matched, key=lambda e: ((e.title or e.url).lower(), e.bm_id or 0))[:limit]
            else:
                ordered = matched[:limit]
            return {"count": total, "results": [e.to_dict() for e in ordered]}

        b0: list[_IndexedBookmark] = []
        b1: list[_IndexedBookmark] = []
        b2: list[_IndexedBookmark] = []
        total = 0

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

    def _cooccurring_tags_local(self, prefix_query: str) -> dict[str, int]:
        required_tags, text_terms = self._parse_query(prefix_query)
        candidate_indices = self._candidate_indices(required_tags)
        entries = self._entries
        candidates = entries if candidate_indices is None else [entries[i] for i in candidate_indices]

        tag_counts: dict[str, int] = {}
        for entry in candidates:
            if text_terms and not all(entry.matches_term(term) for term in text_terms):
                continue
            for tag in entry.tag_names:
                tag_counts[tag] = tag_counts.get(tag, 0) + 1
        return tag_counts

    def _find_by_url_local(self, url: str) -> dict[str, Any] | None:
        hit = self._by_url.get(url)
        if hit is None:
            stripped = url.rstrip("/")
            hit = self._by_url.get(stripped) or self._by_url.get(stripped + "/")
        return hit.to_dict() if hit is not None else None


class LinkdingPlugin(Plugin):
    def __init__(self, *, auto_sync: bool = True, favicon_cache_max_size: int = 512) -> None:
        self.api: PublicAPI
        self.linkding_url: str = ""
        self.api_token: str = ""
        self.max_results: int = 20
        self._store: _BookmarkStore = _BookmarkStore(auto_sync=auto_sync)
        self._publication: _QueryPublication | None = None
        self._favicons: _FaviconCache = _FaviconCache(max_size=favicon_cache_max_size)

    DEFAULT_TRIGGER_KEYWORD = "ld"
    TOOLBAR_MSG_ID = "linkding:status"

    @staticmethod
    def _parse_max_results(raw_value: str | None) -> int:
        if raw_value and raw_value.strip().isdigit():
            parsed = int(raw_value.strip())
            if parsed > 0:
                return parsed
        return 20

    def _apply_setting(self, key: str, value: str | None) -> None:
        if key == "linkding_url":
            self.linkding_url = value.strip().rstrip("/") if value else ""
        elif key == "api_token":
            self.api_token = value.strip() if value else ""
        elif key == "max_results":
            self.max_results = self._parse_max_results(value)

    async def init(self, ctx: Context, params: PluginInitParams) -> None:
        self.api = params.api
        await self.api.on_setting_changed(ctx, self._on_setting_changed)
        await self.api.on_leave_plugin_query(ctx, self._on_leave_plugin_query)

        cache_dir = await self.api.get_cache_folder(ctx)
        self._store.set_cache_dir(cache_dir or "")

        for key in ("linkding_url", "api_token", "max_results"):
            self._apply_setting(key, await self.api.get_setting(ctx, key))

        self._store.configure(self.linkding_url, self.api_token, trigger_sync=True)
        await self._register_cross_plugin_actions(ctx)
        await self._register_plugin_tools(ctx)

    async def _on_leave_plugin_query(self, ctx: Context) -> None:
        self._end_query()
        await self._clear_status(ctx)

    def _end_query(self) -> None:
        if self._publication:
            self._publication.close()
        self._publication = None

    async def _show_status(self, ctx: Context, text: str) -> None:
        msg = ToolbarMsg(
            id=self.TOOLBAR_MSG_ID,
            title=text,
            icon=WoxImage.new_svg(LINKDING_ICON_SVG),
        )
        await self.api.show_toolbar_msg(ctx, msg)

    async def _clear_status(self, ctx: Context) -> None:
        await self.api.clear_toolbar_msg(ctx, self.TOOLBAR_MSG_ID)

    async def sync_index(self, *, force_full: bool = False) -> bool:
        return await self._store.sync(force_full=force_full)

    async def wait_for_sync(self) -> bool | None:
        return await self._store.wait_for_sync()

    async def wait_for_icons(self) -> None:
        if self._publication:
            await self._publication.wait_for_icons()

    async def _on_setting_changed(self, ctx: Context, key: str, value: str) -> None:
        if key in ("linkding_url", "api_token", "max_results"):
            self._end_query()
        self._apply_setting(key, value)
        if key in ("linkding_url", "api_token"):
            self._favicons.clear()
            self._store.clear_disk_cache()
            self._store.configure(self.linkding_url, self.api_token, trigger_sync=True)
        elif key == "max_results":
            self._store.invalidate_search_cache()

    async def query(self, ctx: Context, query: Query) -> QueryResponse:
        self._end_query()
        publication = _QueryPublication(self.api, ctx, self._favicons)
        self._publication = publication
        response = await self._query(ctx, query, publication)
        publication.prepare(response.results)
        return response

    def _bookmark_icon(self, bookmark: dict[str, Any]) -> WoxImage:
        url = bookmark.get("favicon_url")
        return WoxImage.new_url(url) if url else WoxImage.new_svg(LINKDING_ICON_SVG)

    @staticmethod
    def _build_refinements() -> list[QueryRefinement]:
        return [
            QueryRefinement(
                id="status",
                title="i18n:refinement_status_title",
                type=QueryRefinementType.SINGLE_SELECT,
                hotkey=_refinement_hotkey("s"),
                default_value=["all"],
                options=[
                    QueryRefinementOption(value="all", title="i18n:refinement_status_all", keywords=["all", "active"]),
                    QueryRefinementOption(value="unread", title="i18n:refinement_status_unread", keywords=["unread"]),
                    QueryRefinementOption(
                        value="archived", title="i18n:refinement_status_archived", keywords=["archived", "archive"]
                    ),
                ],
            ),
            QueryRefinement(
                id="sort",
                title="i18n:refinement_sort_title",
                type=QueryRefinementType.SINGLE_SELECT,
                hotkey=_refinement_hotkey("o"),
                default_value=["relevance"],
                options=[
                    QueryRefinementOption(
                        value="relevance", title="i18n:refinement_sort_relevance", keywords=["default", "relevance"]
                    ),
                    QueryRefinementOption(
                        value="newest", title="i18n:refinement_sort_newest", keywords=["newest", "recent", "latest"]
                    ),
                    QueryRefinementOption(
                        value="oldest", title="i18n:refinement_sort_oldest", keywords=["oldest", "earliest"]
                    ),
                    QueryRefinementOption(
                        value="title", title="i18n:refinement_sort_title_asc", keywords=["title", "name", "az"]
                    ),
                ],
            ),
        ]

    @staticmethod
    def _extract_refinements(query: Query) -> tuple[str, str]:
        refinements = query.refinements or {}
        raw_status = (refinements.get("status") or "all").strip().lower()
        status = raw_status if raw_status in REFINEMENT_STATUS_VALUES else "all"
        raw_sort = (refinements.get("sort") or "relevance").strip().lower()
        sort_by = raw_sort if raw_sort in REFINEMENT_SORT_VALUES else "relevance"
        return status, sort_by

    def _build_web_url(self, search_text: str, status: str = "all") -> str:
        path = "/bookmarks/archived" if status == "archived" else "/bookmarks"
        q = search_text.strip()
        if status == "unread" and "!unread" not in q.lower().split():
            q = f"{q} !unread".strip()
        if q:
            return f"{self.linkding_url}{path}?q={urllib.parse.quote(q)}"
        return f"{self.linkding_url}{path}"

    async def _query(self, ctx: Context, query: Query, publication: _QueryPublication) -> QueryResponse:
        intent = _parse_query_intent(query)
        if isinstance(intent, _EmptyIntent):
            if not intent.is_selection:
                status, sort_by = self._extract_refinements(query)
                if status != "all" or sort_by != "relevance":
                    return await self._search_bookmarks(ctx, "", status=status, sort_by=sort_by)
            await self._clear_status(ctx)
            sub_title = (
                f"Linkding: {self.linkding_url}"
                if self.linkding_url
                else "i18n:prompt_empty_search"
            )
            layout = QueryLayout(result_preview_width_ratio=0.6) if intent.is_selection else QueryLayout()
            return QueryResponse(
                results=[
                    Result(
                        id="prompt:empty",
                        title="i18n:prompt_empty_search",
                        sub_title=sub_title,
                        icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                    )
                ],
                refinements=[] if intent.is_selection else self._build_refinements(),
                layout=layout,
            )

        if isinstance(intent, _SaveUrlIntent):
            await self._clear_status(ctx)
            return await self._handle_url_input(
                ctx, intent.url, intent.tags, intent.title, is_selection=intent.is_selection
            )

        if isinstance(intent, _TagBrowseIntent):
            return await self._handle_tag_browsing(
                ctx, query, intent.tag_prefix, selected_tags=intent.selected_tags, raw_prefix=intent.raw_prefix
            )

        if isinstance(intent, _SelectionSearchIntent):
            return await self._handle_selection_bookmark_search(ctx, query, intent.search_text, publication)

        status, sort_by = self._extract_refinements(query)
        return await self._search_bookmarks(ctx, intent.search_text, status=status, sort_by=sort_by)

    async def _search_bookmarks(
        self, ctx: Context, search_text: str, *, status: str = "all", sort_by: str = "relevance"
    ) -> QueryResponse:
        refinements = self._build_refinements()
        try:
            resp_data = await self._store.search_bookmarks(
                search_text, self.max_results, status=status, sort_by=sort_by
            )
        except Exception as e:
            await self._clear_status(ctx)
            return QueryResponse(
                results=[self._error_result(e, "i18n:error_search_bookmarks")],
                refinements=refinements,
            )

        raw_bookmarks: list[dict[str, Any]] = resp_data.get("results", [])
        total_count = resp_data.get("count", len(raw_bookmarks))
        await self._show_status(ctx, await self._translate(ctx, "toolbar_bookmarks_found", count=total_count))

        web_search_url = self._build_web_url(search_text, status)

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
                                icon=WoxImage.new_svg(ACTION_OPEN_SVG),
                                is_default=True,
                                action=self._create_open_url_action(web_search_url),
                            )
                        ],
                    )
                ],
                refinements=refinements,
            )

        return QueryResponse(
            results=[
                self._bookmark_result(item, web_search_url, float(len(raw_bookmarks) - index))
                for index, item in enumerate(raw_bookmarks)
            ],
            refinements=refinements,
        )

    def _bookmark_result(
        self, bookmark: dict[str, Any], web_search_url: str, score: float = 0.0,
    ) -> Result:
        bookmark_id = bookmark.get("id")
        url = bookmark.get("url", "")
        title = bookmark.get("title") or bookmark.get("website_title") or url
        tags = " ".join(f"#{tag}" for tag in bookmark.get("tag_names") or [])
        identity = f"bookmark:{bookmark_id}" if bookmark_id is not None else f"bookmark:{url}"
        restore_data: dict[str, str] = {"kind": "bookmark", "url": url}
        if bookmark_id is not None:
            restore_data["id"] = str(bookmark_id)
        return Result(
            id=identity,
            identity_key=identity,
            title=title,
            sub_title=f"{url} · {tags}" if tags else url,
            icon=self._bookmark_icon(bookmark),
            score=score,
            payloads=[QueryResultPayload(type=ResultPayloadType.URL, url=url, title=title)],
            restore=QueryResultRestore(data=restore_data, dynamic=False),
            actions=[
                ResultAction(
                    name="i18n:action_open_url", icon=WoxImage.new_svg(ACTION_OPEN_SVG),
                    is_default=True, action=self._create_open_url_action(url),
                ),
                ResultAction(
                    name="i18n:action_copy_url", icon=WoxImage.new_svg(ACTION_COPY_SVG),
                    action=self._create_copy_url_action(url),
                ),
                ResultAction(
                    name="i18n:action_open_in_linkding", icon=WoxImage.new_svg(ACTION_OPEN_SVG),
                    action=self._create_open_url_action(web_search_url),
                ),
            ],
        )

    async def _handle_selection_bookmark_search(
        self, ctx: Context, query: Query, search_text: str, publication: _QueryPublication,
    ) -> QueryResponse:
        expand = publication.start_selection(
            lambda: self._load_selection_bookmark_result(ctx, query, search_text),
        )

        return QueryResponse(
            results=[self._selection_entry(
                "i18n:selection_searching",
                [WoxPreviewListItem(title="i18n:selection_searching", icon=WoxImage.new_svg(LINKDING_ICON_SVG))],
                self._selection_actions(search_text, expand),
            )],
            layout=QueryLayout(result_preview_width_ratio=0.6),
        )

    async def _resolve_trigger_keyword(self, ctx: Context, query_trigger: str = "") -> str:
        if query_trigger and query_trigger != "*":
            return query_trigger
        try:
            configured_keywords = json.loads(await self.api.get_setting(ctx, "TriggerKeywords") or "[]")
        except (TypeError, ValueError):
            configured_keywords = []
        return next(
            (kw for kw in configured_keywords if isinstance(kw, str) and kw and kw != "*"),
            self.DEFAULT_TRIGGER_KEYWORD,
        )

    async def _load_selection_bookmark_result(
        self, ctx: Context, query: Query, search_text: str,
    ) -> Result:
        try:
            await self._clear_status(ctx)
            resp_data = await self._store.search_bookmarks(search_text, self.max_results)
            trigger_keyword = await self._resolve_trigger_keyword(ctx, query.trigger_keyword)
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
        self, subtitle: str, items: list[WoxPreviewListItem], actions: list[ResultAction],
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
        self, search_text: str, expand: _ActionCallback,
    ) -> list[ResultAction]:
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
        self, ctx: Context, search_text: str, trigger_keyword: str, bookmarks: list[dict[str, Any]],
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
        template = await self.api.get_translation(ctx, key)
        return template.format(**values)

    async def _url_preview(
        self, ctx: Context, template_key: str, url: str, tags: list[str], title: str = "",
    ) -> WoxPreview:
        tags_md = " ".join(f"`#{tag}`" for tag in tags) if tags else await self._translate(ctx, "preview_no_tags")
        return WoxPreview(
            preview_type=WoxPreviewType.MARKDOWN,
            preview_data=await self._translate(ctx, template_key, title=title, url=url, tags=tags_md),
        )

    def _create_open_url_action(self, target_url: str) -> _ActionCallback:
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            webbrowser.open(target_url)

        return _action

    def _create_copy_url_action(self, target_url: str) -> _ActionCallback:
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            await self.api.copy(ctx, CopyParams(type=CopyType.TEXT, text=target_url))

        return _action

    def _create_change_query_action(self, trigger_keyword: str, search_text: str) -> _ActionCallback:
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            await self.api.change_query(
                ctx,
                ChangeQueryParam(
                    query_type=QueryType.INPUT,
                    query_text=f"{trigger_keyword} {search_text}",
                ),
            )

        return _action

    async def _handle_url_input(
        self, ctx: Context, url: str, tags: list[str], title: str = "", *, is_selection: bool = False
    ) -> QueryResponse:
        layout = QueryLayout(result_preview_width_ratio=0.6) if is_selection else QueryLayout()

        try:
            existing_bookmark = await self._store.find_bookmark_by_url(url)
        except Exception as e:
            return QueryResponse(
                results=[self._error_result(e, "i18n:error_check_bookmark")],
                layout=layout,
            )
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
            sub_parts = [part for part in (title, url, tags_str) if part]
            result = Result(
                id=f"bookmark:save:{url}",
                title="i18n:prompt_save_bookmark",
                sub_title=" · ".join(sub_parts),
                icon=WoxImage.new_svg(LINKDING_ICON_SVG),
                actions=[
                    ResultAction(
                        name="i18n:action_save_bookmark", icon=WoxImage.new_svg(ACTION_ADD_SVG),
                        is_default=True, action=self._create_save_bookmark_action(url, tags, title),
                    ),
                    ResultAction(
                        name="i18n:action_open_url", icon=WoxImage.new_svg(ACTION_OPEN_SVG),
                        action=self._create_open_url_action(url),
                    ),
                ],
            )
            if is_selection:
                template_key = "preview_save_bookmark_with_title" if title else "preview_save_bookmark"
                result.preview = await self._url_preview(ctx, template_key, url, tags, title)
        return QueryResponse(results=[result], layout=layout)

    def _create_toast_open_url_action(self, target_url: str) -> Callable[[Context, ToastMsgActionContext], Awaitable[None]]:
        async def _action(ctx: Context, action_ctx: ToastMsgActionContext) -> None:
            webbrowser.open(target_url)

        return _action

    async def _show_save_toast(self, ctx: Context, key: str, target_url: str) -> None:
        msg = await self.api.get_translation(ctx, key)
        web_search_url = f"{self.linkding_url}/bookmarks?q={urllib.parse.quote(target_url)}"
        await self.api.show_toast_msg(
            ctx,
            ShowToastMsgOption(
                title="i18n:plugin_name",
                message=f"{msg}: {target_url}",
                action=ToastMsgAction(
                    name="i18n:action_open_in_linkding",
                    action=self._create_toast_open_url_action(web_search_url),
                ),
            ),
        )

    def _create_save_bookmark_action(self, target_url: str, tags: list[str], title: str = "") -> _ActionCallback:
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            try:
                await self._store.save_bookmark(target_url, tags, title=title)
                await self._show_save_toast(ctx, "notify_bookmark_created", target_url)
            except Exception as e:
                await self.api.show_toast_msg(
                    ctx,
                    ShowToastMsgOption(title="i18n:notify_bookmark_failed", message=str(e)),
                )

        return _action

    async def _handle_tag_browsing(
        self,
        ctx: Context,
        query: Query,
        tag_prefix: str,
        selected_tags: set[str] | None = None,
        raw_prefix: str = "",
    ) -> QueryResponse:
        is_cooccurring = bool(raw_prefix.strip())
        tag_counts: dict[str, int] = {}

        try:
            if is_cooccurring:
                tag_counts = await self._store.get_cooccurring_tags(raw_prefix)
                tags = list(tag_counts.keys())
            else:
                tags = await self._store.get_tags()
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

        trigger = await self._resolve_trigger_keyword(ctx, query.trigger_keyword)
        results: list[Result] = []
        total_matching = len(matching_tags)
        for index, tag in enumerate(matching_tags[: self.max_results]):
            tails: list[ResultTail] = []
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
                self._tag_result(tag, trigger, raw_prefix=raw_prefix, tails=tails, score=tag_score)
            )

        return QueryResponse(results=results)

    def _tag_result(
        self,
        tag: str,
        trigger: str,
        *,
        raw_prefix: str = "",
        tails: list[ResultTail] | None = None,
        score: float = 0.0,
    ) -> Result:
        return Result(
            id=f"tag:{tag}",
            identity_key=f"tag:{tag}",
            title=f"#{tag}",
            sub_title="",
            icon=WoxImage.new_svg(LINKDING_ICON_SVG),
            tails=tails or [],
            score=score,
            restore=QueryResultRestore(data={"kind": "tag", "tag": tag}, dynamic=False),
            actions=[
                ResultAction(
                    name="i18n:tag_action_select",
                    icon=WoxImage.new_svg(ACTION_SEARCH_SVG),
                    is_default=True,
                    prevent_hide_after_action=True,
                    action=self._create_select_tag_action(tag, trigger, raw_prefix),
                ),
            ],
        )

    def _create_select_tag_action(self, tag: str, trigger_keyword: str, raw_prefix: str = "") -> _ActionCallback:
        async def _action(ctx: Context, action_ctx: ActionContext) -> None:
            await self.api.change_query(
                ctx,
                ChangeQueryParam(
                    query_type=QueryType.INPUT,
                    query_text=f"{trigger_keyword} {raw_prefix}#{tag} ",
                ),
            )

        return _action

    async def restore_query_result(self, ctx: Context, request: RestoreQueryResultRequest) -> Result | None:
        kind = request.data.get("kind")
        if kind == "tag":
            tag = (request.data.get("tag") or "").strip()
            if not tag:
                return None
            trigger = await self._resolve_trigger_keyword(ctx)
            return self._tag_result(tag, trigger)

        if kind == "bookmark":
            if not self.linkding_url or not self.api_token:
                return None
            bm_id_raw = request.data.get("id")
            url = (request.data.get("url") or "").strip()
            bookmark: dict[str, Any] | None = None
            if bm_id_raw and bm_id_raw.isdigit():
                bookmark = await self._store.find_bookmark_by_id(int(bm_id_raw))
            elif url:
                bookmark = await self._store.find_bookmark_by_url(url)
            if bookmark is None:
                return None
            bm_url = bookmark.get("url") or url
            web_search_url = f"{self.linkding_url}/bookmarks?q={urllib.parse.quote(bm_url)}"
            result = self._bookmark_result(bookmark, web_search_url)
            favicon_url = bookmark.get("favicon_url")
            if favicon_url:
                result.icon = (await self._favicons.fetch(favicon_url)) or WoxImage.new_svg(LINKDING_ICON_SVG)
            return result

        return None

    async def _save_or_merge_bookmark(
        self, url: str, tags: list[str], title: str = "",
    ) -> tuple[dict[str, Any], bool]:
        clean_tags: list[str] = []
        seen_lower: set[str] = set()
        for raw_tag in tags:
            tag = raw_tag.lstrip("#").strip()
            if tag and tag.lower() not in seen_lower:
                seen_lower.add(tag.lower())
                clean_tags.append(tag)
        clean_title = title.strip()

        existing = await self._store.find_bookmark_by_url(url)
        if existing is not None:
            existing_tags = list(existing.get("tag_names") or [])
            existing_lower = {t.lower() for t in existing_tags}
            new_tags = [t for t in clean_tags if t.lower() not in existing_lower]
            existing_title = (existing.get("title") or "").strip()
            if not new_tags and (not clean_title or clean_title == existing_title):
                return existing, False
            merged_tags = existing_tags + new_tags
            merged_title = clean_title or existing_title
            saved = await self._store.save_bookmark(url, merged_tags, title=merged_title)
            return saved, True

        saved = await self._store.save_bookmark(url, clean_tags, title=clean_title)
        return saved, True

    async def _register_cross_plugin_actions(self, ctx: Context) -> None:
        reg = await self.api.register_result_action(
            ctx,
            RegisterResultActionOption(
                action=ResultActionDescriptor(
                    id="save_to_linkding",
                    name="i18n:result_action_save_to_linkding",
                    type="form",
                    icon=WoxImage.new_svg(ACTION_ADD_SVG),
                    search_aliases=["linkding", "bookmark", "save"],
                    matcher=ResultActionMatcher(
                        types=[ResultPayloadType.URL],
                        url_schemes=["http", "https"],
                    ),
                    form=[
                        create_textbox_setting(
                            key="tags",
                            label="i18n:result_action_tags_label",
                            tooltip="i18n:result_action_tags_tooltip",
                        ),
                        create_textbox_setting(
                            key="title",
                            label="i18n:result_action_title_label",
                            tooltip="i18n:result_action_title_tooltip",
                        ),
                    ],
                ),
                on_submit=self._on_cross_plugin_save_submit,
            ),
        )
        if not reg.success:
            _logger.warning("Failed to register cross-plugin result action: %s", reg.err_msg)

    async def _on_cross_plugin_save_submit(self, ctx: Context, subject: ResultFormActionContext) -> None:
        target_url = (subject.payload.url or "").strip()
        if not target_url:
            return
        if not self.linkding_url:
            await self.api.show_toast_msg(ctx, ShowToastMsgOption(message="i18n:setting_linkding_url_required"))
            return
        if not self.api_token:
            await self.api.show_toast_msg(ctx, ShowToastMsgOption(message="i18n:setting_api_token_required"))
            return

        tags = (subject.values.get("tags") or "").split()
        title = (subject.values.get("title") or "").strip()
        try:
            _, updated = await self._save_or_merge_bookmark(target_url, tags, title=title)
            key = "notify_bookmark_created" if updated else "notify_bookmark_exists"
            await self._show_save_toast(ctx, key, target_url)
        except Exception as exc:
            await self.api.show_toast_msg(
                ctx,
                ShowToastMsgOption(title="i18n:notify_bookmark_failed", message=str(exc)),
            )

    @staticmethod
    def _tool_bookmark_payload(bookmark: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": bookmark.get("id"),
            "url": bookmark.get("url") or "",
            "title": bookmark.get("title") or bookmark.get("website_title") or bookmark.get("url") or "",
            "tag_names": list(bookmark.get("tag_names") or []),
        }

    async def _register_plugin_tools(self, ctx: Context) -> None:
        bookmark_schema = {
            "type": "object",
            "properties": {
                "id": {"type": ["integer", "null"]},
                "url": {"type": "string"},
                "title": {"type": "string"},
                "tag_names": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["url", "title", "tag_names"],
        }
        tools = [
            RegisterPluginToolOption(
                tool=PluginToolDescriptor(
                    name="search_bookmarks",
                    description="i18n:tool_search_bookmarks_desc",
                    input_schema={
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "Search keywords or #tag filters"},
                            "limit": {"type": "integer", "minimum": 1, "maximum": 100},
                        },
                        "additionalProperties": False,
                    },
                    output_schema={
                        "type": "object",
                        "properties": {
                            "count": {"type": "integer"},
                            "bookmarks": {"type": "array", "items": bookmark_schema},
                        },
                        "required": ["count", "bookmarks"],
                    },
                    annotations=PluginToolAnnotations(
                        read_only=True, destructive=False, idempotent=True, requires_ui=False,
                    ),
                ),
                handler=self._tool_search_bookmarks,
            ),
            RegisterPluginToolOption(
                tool=PluginToolDescriptor(
                    name="list_tags",
                    description="i18n:tool_list_tags_desc",
                    input_schema={
                        "type": "object",
                        "properties": {
                            "prefix": {"type": "string", "description": "Optional case-insensitive tag prefix"},
                        },
                        "additionalProperties": False,
                    },
                    output_schema={
                        "type": "object",
                        "properties": {
                            "tags": {"type": "array", "items": {"type": "string"}},
                        },
                        "required": ["tags"],
                    },
                    annotations=PluginToolAnnotations(
                        read_only=True, destructive=False, idempotent=True, requires_ui=False,
                    ),
                ),
                handler=self._tool_list_tags,
            ),
            RegisterPluginToolOption(
                tool=PluginToolDescriptor(
                    name="save_bookmark",
                    description="i18n:tool_save_bookmark_desc",
                    input_schema={
                        "type": "object",
                        "properties": {
                            "url": {"type": "string", "minLength": 1},
                            "title": {"type": "string"},
                            "tags": {"type": "array", "items": {"type": "string"}},
                        },
                        "required": ["url"],
                        "additionalProperties": False,
                    },
                    output_schema={
                        "type": "object",
                        "properties": {
                            "created_or_updated": {"type": "boolean"},
                            "bookmark": bookmark_schema,
                        },
                        "required": ["created_or_updated", "bookmark"],
                    },
                    annotations=PluginToolAnnotations(
                        read_only=False, destructive=False, idempotent=True, requires_ui=False,
                    ),
                ),
                handler=self._tool_save_bookmark,
            ),
        ]
        for option in tools:
            res = await self.api.register_plugin_tool(ctx, option)
            if res.error is not None:
                _logger.warning("Failed to register plugin tool %s: %s", option.tool.name, res.error.message)

    def _require_configured_error(self) -> InvokePluginToolHandlerResult | None:
        if not self.linkding_url or not self.api_token:
            return InvokePluginToolHandlerResult(
                error=PluginToolError(
                    code="NOT_CONFIGURED",
                    message="Linkding URL and API token must be configured",
                )
            )
        return None

    async def _tool_search_bookmarks(
        self, ctx: Context, option: InvokePluginToolHandlerOption,
    ) -> InvokePluginToolHandlerResult:
        if err := self._require_configured_error():
            return err
        query_text = str(option.arguments.get("query") or "")
        raw_limit = option.arguments.get("limit")
        limit = int(raw_limit) if raw_limit is not None else self.max_results
        try:
            resp = await self._store.search_bookmarks(query_text, limit)
        except Exception as exc:
            return InvokePluginToolHandlerResult(
                error=PluginToolError(code="EXECUTION_FAILED", message=str(exc))
            )
        bookmarks = [self._tool_bookmark_payload(bm) for bm in resp.get("results", [])]
        return InvokePluginToolHandlerResult(
            output={"count": int(resp.get("count", len(bookmarks))), "bookmarks": bookmarks}
        )

    async def _tool_list_tags(
        self, ctx: Context, option: InvokePluginToolHandlerOption,
    ) -> InvokePluginToolHandlerResult:
        if err := self._require_configured_error():
            return err
        prefix = str(option.arguments.get("prefix") or "").strip().lower()
        try:
            tags = await self._store.get_tags()
        except Exception as exc:
            return InvokePluginToolHandlerResult(
                error=PluginToolError(code="EXECUTION_FAILED", message=str(exc))
            )
        if prefix:
            tags = [t for t in tags if t.lower().startswith(prefix)]
        return InvokePluginToolHandlerResult(output={"tags": tags})

    async def _tool_save_bookmark(
        self, ctx: Context, option: InvokePluginToolHandlerOption,
    ) -> InvokePluginToolHandlerResult:
        if err := self._require_configured_error():
            return err
        url = str(option.arguments.get("url") or "").strip()
        title = str(option.arguments.get("title") or "").strip()
        raw_tags = option.arguments.get("tags") or []
        tags = [str(t) for t in raw_tags]
        try:
            saved, updated = await self._save_or_merge_bookmark(url, tags, title=title)
        except Exception as exc:
            return InvokePluginToolHandlerResult(
                error=PluginToolError(code="EXECUTION_FAILED", message=str(exc))
            )
        return InvokePluginToolHandlerResult(
            output={
                "created_or_updated": updated,
                "bookmark": self._tool_bookmark_payload(saved),
            }
        )

    WIDGET_BOOKMARKS_ID = "bookmarks-list"
    WIDGET_DEFAULT_MAX_ITEMS = 5
    WIDGET_MAX_ITEMS_LIMIT = 20

    @classmethod
    def _parse_widget_max_items(cls, raw_value: str | None) -> int:
        if raw_value and raw_value.strip().isdigit():
            parsed = int(raw_value.strip())
            if parsed > 0:
                return min(parsed, cls.WIDGET_MAX_ITEMS_LIMIT)
        return cls.WIDGET_DEFAULT_MAX_ITEMS

    def _widget_bookmark_icon(self, bookmark: dict[str, Any]) -> str:
        favicon_url = bookmark.get("favicon_url")
        if favicon_url:
            fresh, cached = self._favicons.get_cached(favicon_url)
            if fresh and cached is not None:
                return f"{cached.image_type.value}:{cached.image_data}"
        return f"svg:{LINKDING_ICON_SVG}"

    async def _resolve_widget_title(
        self, ctx: Context, custom_title: str, filter_query: str, status: str,
    ) -> str:
        if custom_title:
            return custom_title
        parts: list[str] = []
        if status == "unread":
            parts.append(await self._translate(ctx, "refinement_status_unread"))
        elif status == "archived":
            parts.append(await self._translate(ctx, "refinement_status_archived"))
        if filter_query:
            parts.append(filter_query)
        if not parts:
            return "i18n:widget_bookmarks_name"
        return f"Linkding · {' · '.join(parts)}"

    async def get_widget_snapshots(
        self, ctx: Context, option: dict[str, Any],
    ) -> dict[str, Any]:
        snapshots: list[dict[str, Any]] = []
        batch_cache: dict[tuple[str, int, str], dict[str, Any]] = {}

        for req in option.get("Instances", []):
            instance_id = req.get("InstanceId", "")
            widget_id = req.get("WidgetId", "")
            if widget_id != self.WIDGET_BOOKMARKS_ID:
                continue

            settings = req.get("Settings") or {}
            custom_title = (settings.get("title") or "").strip()
            filter_query = (settings.get("filter_query") or "").strip()
            raw_status = (settings.get("status") or "all").strip().lower()
            status = raw_status if raw_status in REFINEMENT_STATUS_VALUES else "all"
            max_items = self._parse_widget_max_items(settings.get("max_items"))
            title = await self._resolve_widget_title(ctx, custom_title, filter_query, status)

            if not self.linkding_url or not self.api_token:
                snapshots.append(
                    {
                        "InstanceId": instance_id,
                        "Title": title,
                        "EmptyState": {
                            "Title": "i18n:widget_empty_unconfigured_title",
                            "Subtitle": "i18n:widget_empty_unconfigured_sub",
                        },
                    }
                )
                continue

            cache_key = (filter_query, max_items, status)
            try:
                if cache_key not in batch_cache:
                    batch_cache[cache_key] = await self._store.search_bookmarks(
                        filter_query, max_items, status=status
                    )
                resp_data = batch_cache[cache_key]
            except Exception as exc:
                snapshots.append(
                    {
                        "InstanceId": instance_id,
                        "Title": title,
                        "Error": str(exc),
                    }
                )
                continue

            web_url = self._build_web_url(filter_query, status)
            card_action_id = f"open:{web_url}"
            actions: list[dict[str, Any]] = [
                {
                    "Id": card_action_id,
                    "Title": "i18n:action_open_in_linkding",
                    "SearchAliases": ["Open in Linkding", "Linkding"],
                }
            ]
            seen_action_ids: set[str] = {card_action_id}

            raw_bookmarks: list[dict[str, Any]] = resp_data.get("results", [])[:max_items]
            if not raw_bookmarks:
                snapshots.append(
                    {
                        "InstanceId": instance_id,
                        "UpdatedAtMs": int(time.time() * 1000),
                        "Title": title,
                        "EmptyState": {
                            "Title": "i18n:widget_empty_no_bookmarks_title",
                            "Subtitle": "i18n:widget_empty_no_bookmarks_sub",
                        },
                        "CardActionIds": [card_action_id],
                        "Actions": actions,
                    }
                )
                continue

            items: list[dict[str, Any]] = []
            for bm in raw_bookmarks:
                bm_url = bm.get("url") or ""
                bm_title = bm.get("title") or bm.get("website_title") or bm_url
                bm_id = str(bm.get("id")) if bm.get("id") is not None else bm_url
                action_id = f"open:{bm_url}"
                if action_id not in seen_action_ids:
                    seen_action_ids.add(action_id)
                    actions.append(
                        {
                            "Id": action_id,
                            "Title": "i18n:action_open_url",
                            "SearchAliases": ["Open in Browser", bm_title],
                        }
                    )
                item: dict[str, Any] = {
                    "Id": bm_id,
                    "Title": bm_title,
                    "Subtitle": bm_url,
                    "Icon": self._widget_bookmark_icon(bm),
                    "ActionId": action_id,
                }
                tags = [f"#{t}" for t in (bm.get("tag_names") or [])[:2]]
                if tags:
                    item["Accessory"] = " ".join(tags)
                items.append(item)

            snapshots.append(
                {
                    "InstanceId": instance_id,
                    "UpdatedAtMs": int(time.time() * 1000),
                    "Title": title,
                    "Items": items,
                    "CardActionIds": [card_action_id],
                    "Actions": actions,
                }
            )

        return {"Snapshots": snapshots}

    async def run_widget_action(
        self, ctx: Context, option: dict[str, Any],
    ) -> dict[str, bool]:
        action_id = (option.get("ActionId") or "").strip()
        if action_id.startswith("open:"):
            target_url = action_id[len("open:"):].strip()
            if target_url:
                webbrowser.open(target_url)
                return {"Success": True}
        return {"Success": False}


plugin = LinkdingPlugin()


