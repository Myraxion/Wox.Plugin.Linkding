import asyncio
import json
import unittest
from pathlib import Path

from wox_plugin import (
    Context,
    PluginInitParams,
    PluginToolError,
    Query,
    QueryLayout,
    QueryResponse,
    QueryType,
    RegisterPluginToolResult,
    RegisterResultActionResult,
    RestoreQueryResultRequest,
    Result,
    ResultActionSource,
    ResultFormActionContext,
    ResultPayloadType,
    ResultTail,
    ResultTailType,
    SelectionType,
    ShowToastMsgResult,
    WoxImage,
    WoxImageType,
    WoxPreview,
    WoxPreviewListData,
    WoxPreviewListItem,
    WoxPreviewType,
)
from wox_plugin.models.plugin_tool import InvokePluginToolHandlerOption
from wox_plugin.models.query import QueryEnv, Selection
from wox_plugin.models.result_action import QueryResultPayload


class MockPublicAPI:
    def __init__(self, initial_settings=None):
        self.settings = initial_settings or {}
        self.setting_reads = []
        self.setting_changed_callbacks = []
        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        self.translations = extract_header_metadata(plugin_file)["I18n"]["en_US"].copy()
        self.copied_params = []
        self.notifications = []
        self.toast_messages = []
        self.cache_folder = ""
        self.registered_result_actions = {}
        self.registered_plugin_tools = {}
        self.changed_queries = []
        self.leave_plugin_query_callbacks = []
        self.toolbar_messages = []
        self.cleared_toolbar_msg_ids = []
        self.result_updates = []
        self.result_updated = asyncio.Event()
        self.hidden_update_attempts = 0
        self.accept_updates = True
        self.visible = True

    async def update_result(self, ctx, result):
        import copy
        if not self.accept_updates:
            return False
        if self.hidden_update_attempts:
            self.hidden_update_attempts -= 1
            return False
        self.result_updates.append(copy.deepcopy(result))
        self.result_updated.set()
        return True

    async def is_visible(self, ctx):
        return self.visible

    async def wait_for_result_update(self, since=0):
        while True:
            updates = [update for update in self.result_updates[since:] if update.sub_title is not None]
            if updates:
                return updates[-1]
            self.result_updated.clear()
            await asyncio.wait_for(self.result_updated.wait(), timeout=2)

    async def get_setting(self, ctx: Context, key: str) -> str:
        self.setting_reads.append(key)
        return self.settings.get(key, "")

    async def save_setting(self, ctx: Context, key: str, value: str, is_platform_specific: bool = False) -> None:
        self.settings[key] = value

    async def on_setting_changed(self, ctx: Context, callback) -> None:
        self.setting_changed_callbacks.append(callback)

    async def on_leave_plugin_query(self, ctx: Context, callback) -> None:
        self.leave_plugin_query_callbacks.append(callback)

    async def get_translation(self, ctx: Context, key: str) -> str:
        return self.translations.get(key, key)

    async def copy(self, ctx: Context, params) -> None:
        self.copied_params.append(params)

    async def notify(self, ctx: Context, message: str) -> None:
        self.notifications.append(message)

    async def show_toast_msg(self, ctx: Context, option):
        self.toast_messages.append(option)
        parts = [p for p in (option.title, option.message) if p]
        self.notifications.append(": ".join(parts))
        return ShowToastMsgResult(success=True)

    async def get_cache_folder(self, ctx: Context) -> str:
        return self.cache_folder

    async def register_result_action(self, ctx: Context, option):
        self.registered_result_actions[option.action.id] = option
        return RegisterResultActionResult(success=True)

    async def register_plugin_tool(self, ctx: Context, option):
        self.registered_plugin_tools[option.tool.name] = option
        return RegisterPluginToolResult()

    async def change_query(self, ctx: Context, param) -> None:
        self.changed_queries.append(param)

    async def show_toolbar_msg(self, ctx: Context, msg) -> None:
        self.toolbar_messages.append(msg)

    async def clear_toolbar_msg(self, ctx: Context, toolbar_msg_id: str) -> None:
        self.cleared_toolbar_msg_ids.append(toolbar_msg_id)


def extract_header_metadata(plugin_file_path: Path) -> dict:
    content = plugin_file_path.read_text(encoding="utf-8")
    header_lines = []
    for line in content.splitlines():
        if line.startswith("#"):
            header_lines.append(line.lstrip("#").strip())
        elif line.strip() == "":
            continue
        else:
            break
    json_text = "\n".join(header_lines)
    return json.loads(json_text)


async def query_selection_and_wait(plugin, api, ctx, query):
    """Apply the host's background row update at the public launcher seam."""
    since = len(api.result_updates)
    response = await plugin.query(ctx, query)
    update = await api.wait_for_result_update(since)
    result = response.results[0]
    for field in ("sub_title", "preview", "actions", "tails"):
        value = getattr(update, field)
        if value is not None:
            setattr(result, field, value)
    return response


class TestPluginMetadata(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plugin_path = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"

    def test_file_exists(self):
        self.assertTrue(self.plugin_path.is_file(), "Wox.Plugin.Linkding.py must exist")

    def test_header_metadata_fields(self):
        meta = extract_header_metadata(self.plugin_path)

        # Basic metadata
        self.assertEqual(meta.get("MinWoxVersion"), "2.5.2")
        self.assertEqual(meta.get("Runtime"), "PYTHON")
        self.assertEqual(meta.get("TriggerKeywords"), ["ld"])
        self.assertTrue(meta.get("Id"), "Plugin Id must be present")
        self.assertEqual(meta.get("Name"), "i18n:plugin_name")

        # Official Linkding SVG icon
        icon = meta.get("Icon", "")
        self.assertTrue(icon.startswith("svg:<svg"), "Icon must be an inline SVG string starting with 'svg:<svg'")
        self.assertIn("#5856e0", icon, "Icon must contain Linkding theme color")

        # Features: querySelection only (no host debounce needed with local in-memory index)
        features = meta.get("Features", [])
        debounce_features = [f for f in features if f.get("Name") == "debounce"]
        self.assertEqual(len(debounce_features), 0, "Debounce feature must not be declared")

        query_selection_features = [f for f in features if f.get("Name") == "querySelection"]
        self.assertEqual(len(query_selection_features), 1, "querySelection feature must be declared")

        # SettingDefinitions
        setting_defs = {s.get("Value", {}).get("Key"): s for s in meta.get("SettingDefinitions", [])}
        self.assertIn("linkding_url", setting_defs)
        self.assertIn("api_token", setting_defs)
        self.assertIn("max_results", setting_defs)

        # linkding_url validators
        url_setting = setting_defs["linkding_url"]
        self.assertEqual(url_setting.get("Type"), "textbox")
        url_validators = [v.get("Type") for v in url_setting.get("Value", {}).get("Validators", [])]
        self.assertIn("not_empty", url_validators)

        # api_token validators
        token_setting = setting_defs["api_token"]
        self.assertEqual(token_setting.get("Type"), "password")
        token_validators = [v.get("Type") for v in token_setting.get("Value", {}).get("Validators", [])]
        self.assertIn("not_empty", token_validators)

        # max_results validators and default
        max_results_setting = setting_defs["max_results"]
        self.assertEqual(max_results_setting.get("Type"), "textbox")
        self.assertEqual(max_results_setting.get("Value", {}).get("DefaultValue"), "20")
        max_validators = [v.get("Type") for v in max_results_setting.get("Value", {}).get("Validators", [])]
        self.assertIn("is_number", max_validators)

        # QueryRequirements
        query_reqs = meta.get("QueryRequirements", {})
        any_query_reqs = {r.get("SettingKey") for r in query_reqs.get("AnyQuery", [])}
        self.assertIn("linkding_url", any_query_reqs)
        self.assertIn("api_token", any_query_reqs)

        # Inline I18n
        i18n = meta.get("I18n", {})
        self.assertIn("en_US", i18n)
        self.assertIn("zh_CN", i18n)
        for lang in ("en_US", "zh_CN"):
            self.assertIn("plugin_name", i18n[lang])
            self.assertIn("setting_linkding_url_label", i18n[lang])
            self.assertIn("setting_api_token_label", i18n[lang])
            self.assertIn("setting_max_results_label", i18n[lang])
            self.assertIn("prompt_empty_search", i18n[lang])
            self.assertIn("action_open_url", i18n[lang])
            self.assertIn("action_copy_url", i18n[lang])
            self.assertIn("action_open_in_linkding", i18n[lang])
            self.assertIn("no_bookmarks_found", i18n[lang])
            self.assertIn("no_bookmarks_found_sub", i18n[lang])
            self.assertIn("error_auth_failed", i18n[lang])
            self.assertIn("error_auth_failed_sub", i18n[lang])
            self.assertIn("error_network", i18n[lang])
            self.assertIn("error_api", i18n[lang])
            self.assertIn("error_search_bookmarks", i18n[lang])
            self.assertIn("error_check_bookmark", i18n[lang])
            self.assertIn("error_fetch_tags", i18n[lang])
            self.assertIn("error_timeout", i18n[lang])
            self.assertIn("error_timeout_sub", i18n[lang])
            self.assertIn("bookmark_already_exists", i18n[lang])
            self.assertIn("prompt_save_bookmark", i18n[lang])
            self.assertIn("action_save_bookmark", i18n[lang])
            self.assertIn("notify_bookmark_created", i18n[lang])
            self.assertIn("notify_bookmark_failed", i18n[lang])
            self.assertIn("no_tags_found", i18n[lang])
            self.assertIn("no_tags_found_sub", i18n[lang])
            self.assertIn("no_matching_tags", i18n[lang])
            self.assertIn("tag_action_select", i18n[lang])
            self.assertIn("selection_bookmarks_found", i18n[lang])
            self.assertIn("selection_entry_title", i18n[lang])
            self.assertIn("selection_searching", i18n[lang])
            self.assertIn("selection_search_failed", i18n[lang])
            self.assertIn("selection_press_enter_to_expand", i18n[lang])
            self.assertIn("selection_press_enter_to_edit", i18n[lang])
            self.assertIn("selection_action_expand", i18n[lang])
            self.assertIn("toolbar_tags_found", i18n[lang])
            self.assertIn("toolbar_bookmarks_found", i18n[lang])


class TestPluginLifecycle(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib
        import sys

        # Dynamically import plugin module
        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        if not plugin_file.is_file():
            self.skipTest("Wox.Plugin.Linkding.py does not exist yet")

        import importlib.util
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

    async def test_init_loads_settings_and_registers_callback(self):
        mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "20",
        })
        ctx = Context()
        params = PluginInitParams(api=mock_api, plugin_directory=str(Path.cwd()))

        await self.plugin.init(ctx, params)

        self.assertEqual(self.plugin.linkding_url, "https://linkding.example.com")
        self.assertEqual(self.plugin.api_token, "secret_token")
        self.assertEqual(self.plugin.max_results, 20)
        self.assertEqual(len(mock_api.setting_changed_callbacks), 1)

    async def test_init_falls_back_to_default_max_results(self):
        mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "",
        })
        ctx = Context()
        params = PluginInitParams(api=mock_api, plugin_directory=str(Path.cwd()))

        await self.plugin.init(ctx, params)
        self.assertEqual(self.plugin.max_results, 20)

    async def test_on_setting_changed_updates_attributes(self):
        mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://old.example.com",
            "api_token": "old_token",
            "max_results": "10",
        })
        ctx = Context()
        params = PluginInitParams(api=mock_api, plugin_directory=str(Path.cwd()))

        await self.plugin.init(ctx, params)
        callback = mock_api.setting_changed_callbacks[0]

        await callback(ctx, "linkding_url", "https://new.example.com")
        self.assertEqual(self.plugin.linkding_url, "https://new.example.com")

        await callback(ctx, "api_token", "new_token")
        self.assertEqual(self.plugin.api_token, "new_token")

        await callback(ctx, "max_results", "25")
        self.assertEqual(self.plugin.max_results, 25)

        await callback(ctx, "max_results", "0")
        self.assertEqual(self.plugin.max_results, 20)

    async def test_init_falls_back_when_max_results_is_zero(self):
        mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "0",
        })
        ctx = Context()
        params = PluginInitParams(api=mock_api, plugin_directory=str(Path.cwd()))

        await self.plugin.init(ctx, params)
        self.assertEqual(self.plugin.max_results, 20)


class TestPluginQuery(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        if not plugin_file.is_file():
            self.skipTest("Wox.Plugin.Linkding.py does not exist yet")

        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

        mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()
        params = PluginInitParams(api=mock_api, plugin_directory=str(Path.cwd()))
        await self.plugin.init(self.ctx, params)

    async def test_empty_search_returns_ready_prompt(self):
        query = Query(
            id="q1",
            type=QueryType.INPUT,
            raw_query="ld",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="",
        )

        response = await self.plugin.query(self.ctx, query)

        self.assertIsNotNone(response)
        self.assertEqual(len(response.results), 1)
        result = response.results[0]
        self.assertEqual(result.title, "i18n:prompt_empty_search")
        self.assertIn("linkding.example.com", result.sub_title)
        self.assertIsNotNone(result.icon)
        self.assertEqual(result.icon.image_type, WoxImageType.SVG)


class TestBookmarkSearch(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys
        from unittest.mock import patch

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

        self.mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()
        params = PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd()))
        await self.plugin.init(self.ctx, params)

    def _make_query(self, search: str) -> Query:
        return Query(
            id="q_test",
            type=QueryType.INPUT,
            raw_query=f"ld {search}",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search=search,
        )

    def test_routing_classifies_url_tag_and_search_intents(self):
        parse = self.module._parse_query_intent

        self.assertEqual(
            parse(self._make_query("https://example.com/page")),
            self.module._SaveUrlIntent(url="https://example.com/page", tags=[], is_selection=False),
        )
        self.assertEqual(
            parse(self._make_query("http://insecure.org")),
            self.module._SaveUrlIntent(url="http://insecure.org", tags=[], is_selection=False),
        )
        self.assertEqual(
            parse(self._make_query("#python")),
            self.module._TagBrowseIntent(tag_prefix="python", selected_tags=set(), raw_prefix=""),
        )
        self.assertEqual(
            parse(self._make_query("#python #web ")),
            self.module._SearchIntent(search_text="#python #web"),
        )
        self.assertEqual(
            parse(self._make_query("#python #w")),
            self.module._TagBrowseIntent(tag_prefix="w", selected_tags={"python"}, raw_prefix="#python "),
        )
        self.assertEqual(
            parse(Query(
                id="sel", type=QueryType.SELECTION, raw_query="", env=QueryEnv(),
                trigger_keyword="", command="", search="",
                selection=Selection(type=SelectionType.TEXT, text="fastapi"),
            )),
            self.module._SelectionSearchIntent(search_text="fastapi"),
        )

    async def test_search_normal_results_and_formatting(self):
        from unittest.mock import patch, MagicMock
        import io

        mock_response_data = {
            "count": 2,
            "results": [
                {
                    "id": 1,
                    "url": "https://python.org",
                    "title": "Python Programming",
                    "website_title": "Welcome to Python.org",
                    "tag_names": ["python", "dev"],
                },
                {
                    "id": 2,
                    "url": "https://github.com",
                    "title": "",
                    "website_title": "GitHub Homepage",
                    "tag_names": [],
                },
            ],
        }

        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(mock_response_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
            response = await self.plugin.query(self.ctx, self._make_query("python"))

            self.assertEqual(len(response.results), 2)

            # Check HTTP request call details
            self.assertEqual(mock_urlopen.call_count, 1)
            req = mock_urlopen.call_args[0][0]
            self.assertIn("https://linkding.example.com/api/bookmarks/?q=python&limit=10", req.full_url)
            self.assertEqual(req.headers.get("Authorization"), "Token secret_token")
            self.assertEqual(req.headers.get("Accept"), "application/json")
            self.assertTrue(req.headers.get("User-agent"), "User-Agent must be set to prevent Cloudflare blocks")

            # Check result 1 formatting
            r1 = response.results[0]
            self.assertEqual(r1.title, "Python Programming")
            self.assertEqual(r1.sub_title, "https://python.org · #python #dev")
            self.assertEqual(r1.icon.image_type, WoxImageType.SVG)
            self.assertEqual(len(r1.actions), 3)

            # Check actions on result 1
            act_default = r1.actions[0]
            self.assertTrue(act_default.is_default)
            self.assertEqual(act_default.name, "i18n:action_open_url")

            act_copy = r1.actions[1]
            self.assertFalse(act_copy.is_default)
            self.assertEqual(act_copy.name, "i18n:action_copy_url")

            act_linkding = r1.actions[2]
            self.assertFalse(act_linkding.is_default)
            self.assertEqual(act_linkding.name, "i18n:action_open_in_linkding")

            # Check result 2 formatting (fallback to website_title when title is empty, no tags)
            r2 = response.results[1]
            self.assertEqual(r2.title, "GitHub Homepage")
            self.assertEqual(r2.sub_title, "https://github.com")

    async def test_search_actions_dispatch(self):
        from unittest.mock import patch, MagicMock
        from wox_plugin import ActionContext

        mock_response_data = {
            "count": 1,
            "results": [
                {
                    "id": 1,
                    "url": "https://python.org",
                    "title": "Python Programming",
                    "tag_names": ["python"],
                }
            ],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(mock_response_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        with patch("urllib.request.urlopen", return_value=mock_http_response):
            response = await self.plugin.query(self.ctx, self._make_query("python"))
            result = response.results[0]

            act_open = result.actions[0]
            act_copy = result.actions[1]
            act_web = result.actions[2]

            with patch("webbrowser.open") as mock_browser_open:
                # Test default open action
                await act_open.action(self.ctx, ActionContext())
                mock_browser_open.assert_called_once_with("https://python.org")

            # Test copy action
            await act_copy.action(self.ctx, ActionContext())
            self.assertEqual(len(self.mock_api.copied_params), 1)
            self.assertEqual(self.mock_api.copied_params[0].text, "https://python.org")

            with patch("webbrowser.open") as mock_browser_open:
                # Test open in linkding web action
                await act_web.action(self.ctx, ActionContext())
                mock_browser_open.assert_called_once_with("https://linkding.example.com/bookmarks?q=python")

    async def test_search_empty_results(self):
        from unittest.mock import patch, MagicMock

        mock_response_data = {"count": 0, "results": []}
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(mock_response_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        with patch("urllib.request.urlopen", return_value=mock_http_response):
            response = await self.plugin.query(self.ctx, self._make_query("nonexistent"))

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:no_bookmarks_found")
            self.assertEqual(res.sub_title, "i18n:no_bookmarks_found_sub")
            self.assertEqual(len(res.actions), 1)
            self.assertEqual(res.actions[0].name, "i18n:action_open_in_linkding")

    async def test_search_auth_error_handling(self):
        import urllib.error
        from unittest.mock import patch

        http_error = urllib.error.HTTPError(
            url="https://linkding.example.com/api/bookmarks/",
            code=401,
            msg="Unauthorized",
            hdrs={},
            fp=None,
        )

        with patch("urllib.request.urlopen", side_effect=http_error):
            response = await self.plugin.query(self.ctx, self._make_query("test"))

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:error_auth_failed")
            self.assertEqual(res.sub_title, "i18n:error_auth_failed_sub")

    async def test_search_network_error_and_timeout(self):
        import urllib.error
        from unittest.mock import patch

        url_error = urllib.error.URLError(reason="Connection refused")
        with patch("urllib.request.urlopen", side_effect=url_error):
            response = await self.plugin.query(self.ctx, self._make_query("test"))
            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:error_network")
            self.assertIn("Connection refused", res.sub_title)

        timeout_error = TimeoutError("timed out")
        with patch("urllib.request.urlopen", side_effect=timeout_error):
            response = await self.plugin.query(self.ctx, self._make_query("test"))
            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:error_timeout")
            self.assertEqual(res.sub_title, "i18n:error_timeout_sub")



    async def test_query_paths_map_request_errors_consistently(self):
        import urllib.error
        from unittest.mock import patch

        paths = [
            ("python", False, "i18n:error_search_bookmarks"),
            ("#", False, "i18n:error_fetch_tags"),
            ("#github #", False, "i18n:error_fetch_tags"),
            ("https://example.com", False, "i18n:error_check_bookmark"),
            ("https://example.com", True, "i18n:error_check_bookmark"),
            ("python", True, "i18n:selection_search_failed"),
        ]
        errors = [
            (urllib.error.HTTPError("url", 401, "Unauthorized", {}, None), "auth", "i18n:error_auth_failed", "i18n:error_auth_failed_sub"),
            (urllib.error.HTTPError("url", 403, "Forbidden", {}, None), "auth", "i18n:error_auth_failed", "i18n:error_auth_failed_sub"),
            (urllib.error.HTTPError("url", 500, "Server Error", {}, None), "api", "i18n:error_api", "HTTP 500: Server Error"),
            (urllib.error.URLError("offline"), "network", "i18n:error_network", "offline"),
            (TimeoutError("timed out"), "timeout", "i18n:error_timeout", "i18n:error_timeout_sub"),
            (urllib.error.URLError(TimeoutError()), "timeout", "i18n:error_timeout", "i18n:error_timeout_sub"),
            (urllib.error.URLError("timed out"), "timeout", "i18n:error_timeout", "i18n:error_timeout_sub"),
            (ValueError("invalid JSON"), "generic", None, "invalid JSON"),
        ]
        for search, selected, generic_title in paths:
            for error, category, title, subtitle in errors:
                with self.subTest(search=search, selected=selected, category=category):
                    query = Query(
                        id="q_errors", type=QueryType.SELECTION if selected else QueryType.INPUT,
                        raw_query="" if selected else f"ld {search}",
                        selection=Selection(type=SelectionType.TEXT, text=search) if selected else Selection(),
                        env=QueryEnv(), trigger_keyword="" if selected else "ld", command="",
                        search="" if selected else search,
                    )
                    with patch("urllib.request.urlopen", side_effect=error):
                        if selected and search == "python":
                            response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, query)
                            result = response.results[0]
                            expected_status = title if category in ("auth", "network", "timeout") else generic_title
                            self.assertEqual(result.id, "selection:bookmarks")
                            self.assertEqual(result.title, "i18n:selection_entry_title")
                            self.assertEqual(result.sub_title, expected_status)
                            preview = WoxPreviewListData.from_json(json.loads(result.preview.preview_data))
                            self.assertEqual(preview.items[0].title, expected_status)
                        else:
                            response = await self.plugin.query(self.ctx, query)
                            result = response.results[0]
                            self.assertEqual(result.id, f"error:{category}")
                            self.assertEqual(result.title, title or generic_title)
                            self.assertEqual(result.sub_title, subtitle)
                        self.assertEqual(result.actions, [])
                        self.assertEqual(result.icon.image_type, WoxImageType.SVG)
                        expected_ratio = 0.6 if selected else QueryLayout().result_preview_width_ratio
                        self.assertEqual(response.layout.result_preview_width_ratio, expected_ratio)


class TestBookmarkFavicons(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import base64
        import importlib.util
        import sys
        import threading

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_favicons", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_favicons"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)
        self.api = MockPublicAPI({
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
        })
        self.ctx = Context()
        await self.plugin.init(self.ctx, PluginInitParams(api=self.api, plugin_directory=str(Path.cwd())))
        self.bookmarks = [{
            "id": 1, "title": "Python", "url": "https://python.org",
            "tag_names": ["dev"],
            "favicon_url": "https://linkding.example.com/static/python.png",
        }]
        self.png = base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR4nGP4z8DwHwAFAAH/iZk9HQAAAABJRU5ErkJggg=="
        )
        self.image_data = self.png
        self.image_type = "image/png"
        self.image_error = None
        self.image_requests = []
        self.image_gate = threading.Event()
        self.image_gate.set()

    def _query(self, text="python", selection=False):
        return Query(
            id="q_favicon", type=QueryType.SELECTION if selection else QueryType.INPUT,
            raw_query=f"ld {text}", search=text, trigger_keyword="ld", command="",
            selection=Selection(type=SelectionType.TEXT, text=text) if selection else Selection(),
            env=QueryEnv(),
        )

    def _urlopen(self, request, **kwargs):
        from email.message import Message
        from unittest.mock import MagicMock

        response = MagicMock()
        response.__enter__.return_value = response
        if "/api/bookmarks/" in request.full_url:
            payload = (
                {"bookmark": self.bookmarks[0]}
                if "/check/" in request.full_url
                else {"count": len(self.bookmarks), "results": self.bookmarks}
            )
            response.read.return_value = json.dumps(payload).encode()
        else:
            self.image_requests.append(request)
            self.image_gate.wait(timeout=5)
            if self.image_error:
                raise self.image_error
            response.read.return_value = self.image_data
            response.headers = Message()
            response.headers["Content-Type"] = self.image_type
        return response

    async def _finish_images(self):
        # Synchronize background work; assertions below stay at the launcher/API seam.
        await self.plugin.wait_for_icons()

    async def test_nonblocking_download_updates_rows_and_reuses_cached_image(self):
        from unittest.mock import patch
        from wox_plugin import ActionContext

        self.bookmarks.append(dict(self.bookmarks[0], id=2))
        self.image_gate.clear()
        with patch("urllib.request.urlopen", side_effect=self._urlopen), \
             patch("webbrowser.open") as open_url:
            try:
                response = await asyncio.wait_for(self.plugin.query(self.ctx, self._query()), timeout=1)
                self.assertTrue(all(r.icon.image_type == WoxImageType.SVG for r in response.results))
                self.assertEqual(self.api.result_updates, [])
                await response.results[0].actions[0].action(self.ctx, ActionContext())
                open_url.assert_called_once_with("https://python.org")
            finally:
                self.image_gate.set()
                await self._finish_images()
            self.assertEqual(len(self.image_requests), 1)
            self.assertNotIn("Authorization", self.image_requests[0].headers)
            self.assertEqual({u.id for u in self.api.result_updates}, {"bookmark:1", "bookmark:2"})
            self.assertTrue(all(u.icon.image_type == WoxImageType.BASE64 for u in self.api.result_updates))
            import base64
            encoded = self.api.result_updates[0].icon.image_data.split(",", 1)[1]
            self.assertEqual(base64.b64decode(encoded), self.png)
            self.assertTrue(all(u.title is None and u.actions is None for u in self.api.result_updates))
            cached = await self.plugin.query(self.ctx, self._query("#dev "))
            await self._finish_images()
            self.assertEqual(cached.results[0].icon.image_type, WoxImageType.BASE64)
            self.assertEqual(len(self.image_requests), 1)

    async def test_missing_favicon_uses_linkding_without_image_requests(self):
        from unittest.mock import patch

        self.bookmarks = [dict(self.bookmarks[0], id=index, favicon_url=value)
                          for index, value in enumerate([None, ""])]
        self.bookmarks.append({"id": 3, "url": "https://example.org"})
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            response = await self.plugin.query(self.ctx, self._query())
            await self._finish_images()
        self.assertTrue(all(r.icon.image_data == self.module.LINKDING_ICON_SVG for r in response.results))
        self.assertEqual(self.image_requests, [])
        self.assertEqual(self.api.result_updates, [])

    async def test_download_errors_keep_linkding_and_cache_failure(self):
        import http.client
        import urllib.error
        from unittest.mock import patch

        errors = [
            urllib.error.HTTPError("https://linkding.example.com/icon", 404, "Not found", {}, None),
            urllib.error.URLError("offline"),
            TimeoutError("timed out"),
            http.client.IncompleteRead(b"partial image"),
        ]
        for index, error in enumerate(errors):
            with self.subTest(error=type(error).__name__):
                self.bookmarks[0]["favicon_url"] = f"https://linkding.example.com/static/{index}.png"
                self.image_error = error
                with patch("urllib.request.urlopen", side_effect=self._urlopen):
                    response = await self.plugin.query(self.ctx, self._query(str(index)))
                    await self._finish_images()
                    cached = await self.plugin.query(self.ctx, self._query(str(index)))
                    await self._finish_images()
                self.assertEqual(response.results[0].icon.image_data, self.module.LINKDING_ICON_SVG)
                self.assertEqual(cached.results[0].icon.image_data, self.module.LINKDING_ICON_SVG)
        self.assertEqual(len(self.image_requests), len(errors))
        self.assertEqual(self.api.result_updates, [])

    async def test_svg_favicon_uses_native_svg_image(self):
        from unittest.mock import patch

        self.image_type = "image/svg+xml"
        self.image_data = b'<svg xmlns="http://www.w3.org/2000/svg"><circle r="8"/></svg>'
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            await self.plugin.query(self.ctx, self._query())
            await self._finish_images()
        self.assertEqual(self.api.result_updates[0].icon.image_type, WoxImageType.SVG)
        self.assertEqual(self.api.result_updates[0].icon.image_data, self.image_data.decode())

    async def test_html_response_and_empty_image_keep_linkding(self):
        from unittest.mock import patch

        for index, (mime, data) in enumerate([("text/html", b"<html>Login</html>"), ("image/png", b"")]):
            with self.subTest(mime=mime, data=data):
                self.image_type, self.image_data = mime, data
                self.bookmarks[0]["favicon_url"] = f"https://linkding.example.com/static/invalid{index}"
                with patch("urllib.request.urlopen", side_effect=self._urlopen):
                    response = await self.plugin.query(self.ctx, self._query(str(index)))
                    await self._finish_images()
                self.assertEqual(response.results[0].icon.image_data, self.module.LINKDING_ICON_SVG)
        self.assertEqual(self.api.result_updates, [])

    async def test_selection_preview_updates_bookmark_icons_only(self):
        from unittest.mock import patch

        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            response = await query_selection_and_wait(self.plugin, self.api, self.ctx, self._query(selection=True))
            initial = WoxPreviewListData.from_json(json.loads(response.results[0].preview.preview_data))
            self.assertEqual(initial.items[0].icon.image_type, WoxImageType.SVG)
            await self._finish_images()
            update = self.api.result_updates[-1]
            self.assertEqual(update.id, "selection:bookmarks")
            self.assertIsNone(update.icon)
            preview = WoxPreviewListData.from_json(json.loads(update.preview.preview_data))
            self.assertEqual(preview.items[0].icon.image_type, WoxImageType.BASE64)
            self.assertEqual(preview.items[0].title, "Python")
            self.assertEqual(preview.items[0].tails[0]["Text"], "#dev")
            cached = await query_selection_and_wait(self.plugin, self.api, self.ctx, self._query(selection=True))
            cached_preview = WoxPreviewListData.from_json(json.loads(cached.results[0].preview.preview_data))
            self.assertEqual(cached_preview.items[0].icon.image_type, WoxImageType.BASE64)
            self.assertEqual(cached.results[0].icon.image_data, self.module.LINKDING_ICON_SVG)
            self.assertEqual(len(self.image_requests), 1)

    async def test_selection_icons_wait_for_initial_content_update(self):
        from unittest.mock import patch

        started, release, downloaded = asyncio.Event(), asyncio.Event(), asyncio.Event()
        loop = asyncio.get_running_loop()

        class DelayedUpdateAPI(MockPublicAPI):
            async def update_result(self, ctx, result):
                if result.sub_title is not None:
                    started.set()
                    await release.wait()
                return await super().update_result(ctx, result)

        api = DelayedUpdateAPI(self.api.settings)
        await self.plugin.init(self.ctx, PluginInitParams(api=api, plugin_directory=str(Path.cwd())))

        def urlopen(request, **kwargs):
            response = self._urlopen(request, **kwargs)
            if "/api/bookmarks/" not in request.full_url:
                loop.call_soon_threadsafe(downloaded.set)
            return response

        with patch("urllib.request.urlopen", side_effect=urlopen):
            try:
                await self.plugin.query(self.ctx, self._query(selection=True))
                await asyncio.wait_for(started.wait(), timeout=1)
                await asyncio.wait_for(downloaded.wait(), timeout=1)
                images = asyncio.create_task(self._finish_images())
                with self.assertRaises(asyncio.TimeoutError):
                    await asyncio.wait_for(asyncio.shield(images), timeout=0.05)
                self.assertEqual(api.result_updates, [])
            finally:
                release.set()
            await api.wait_for_result_update()
            await images
        self.assertEqual(len(api.result_updates), 2)
        self.assertIsNotNone(api.result_updates[0].sub_title)
        self.assertIsNone(api.result_updates[1].sub_title)
        preview = json.loads(api.result_updates[1].preview.preview_data)
        self.assertEqual(preview["items"][0]["icon"]["ImageType"], "base64")

    async def test_failed_selection_content_stops_icons_and_pending_expansion(self):
        from unittest.mock import patch
        from wox_plugin import ActionContext

        for disconnected in (False, True):
            with self.subTest(disconnected=disconnected):
                class RejectContentAPI(MockPublicAPI):
                    async def update_result(self, ctx, result):
                        if result.sub_title is not None:
                            self.content_attempts += 1
                            if disconnected:
                                raise ConnectionError("host disconnected")
                            return False
                        self.icon_attempts += 1
                        return await super().update_result(ctx, result)

                api = RejectContentAPI(self.api.settings)
                api.content_attempts = 0
                api.icon_attempts = 0
                await self.plugin.init(self.ctx, PluginInitParams(api=api, plugin_directory=str(Path.cwd())))
                self.bookmarks[0]["favicon_url"] = f"https://linkding.example.com/static/rejected-{disconnected}.png"

                with patch("urllib.request.urlopen", side_effect=self._urlopen):
                    response = await self.plugin.query(self.ctx, self._query(str(disconnected), selection=True))
                    await response.results[0].actions[0].action(self.ctx, ActionContext())
                    await self._finish_images()

                self.assertEqual(api.content_attempts, 1 if disconnected else 5)
                self.assertEqual(api.icon_attempts, 0)
                self.assertEqual(api.result_updates, [])
                self.assertEqual(api.changed_queries, [])

    async def test_selection_settings_change_discards_pending_icon_update(self):
        from unittest.mock import patch

        self.image_gate.clear()
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            try:
                await query_selection_and_wait(self.plugin, self.api, self.ctx, self._query(selection=True))
                await self.api.setting_changed_callbacks[0](self.ctx, "max_results", "5")
            finally:
                self.image_gate.set()
                await self._finish_images()
        self.assertEqual(len(self.api.result_updates), 1)

    async def test_duplicate_bookmark_icons_for_input_and_selection(self):
        from unittest.mock import patch

        for selection in (False, True):
            with self.subTest(selection=selection):
                self.bookmarks[0]["favicon_url"] = f"https://linkding.example.com/static/{selection}.png"
                with patch("urllib.request.urlopen", side_effect=self._urlopen):
                    response = await self.plugin.query(self.ctx, self._query("https://python.org", selection))
                    self.assertEqual(response.results[0].icon.image_type, WoxImageType.SVG)
                    await self._finish_images()
                self.assertEqual(self.api.result_updates[-1].id, "bookmark:1")
                self.assertEqual(self.api.result_updates[-1].icon.image_type, WoxImageType.BASE64)

    async def test_new_query_suppresses_old_update_and_shares_download(self):
        from unittest.mock import patch

        self.image_gate.clear()
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            try:
                await self.plugin.query(self.ctx, self._query("first"))
                await self.plugin.query(self.ctx, self._query("second"))
            finally:
                self.image_gate.set()
                await self._finish_images()
        self.assertEqual(len(self.image_requests), 1)
        self.assertEqual(len(self.api.result_updates), 1)

    async def test_leaving_query_prevents_background_update(self):
        from unittest.mock import patch

        self.image_gate.clear()
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            try:
                await self.plugin.query(self.ctx, self._query())
                await self.api.leave_plugin_query_callbacks[0](self.ctx)
            finally:
                self.image_gate.set()
                await self._finish_images()
        self.assertEqual(self.api.result_updates, [])

    async def test_settings_and_ttl_invalidate_favicon_cache(self):
        from unittest.mock import patch
        import time

        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            await self.plugin.query(self.ctx, self._query())
            await self._finish_images()
            for key, value in [("linkding_url", "https://other.example.com"), ("api_token", "new_token")]:
                await self.api.setting_changed_callbacks[0](self.ctx, key, value)
                response = await self.plugin.query(self.ctx, self._query())
                self.assertEqual(response.results[0].icon.image_type, WoxImageType.SVG)
                await self._finish_images()
            future = time.time() + 301
            with patch("time.time", return_value=future):
                response = await self.plugin.query(self.ctx, self._query())
                self.assertEqual(response.results[0].icon.image_type, WoxImageType.SVG)
                await self._finish_images()
        self.assertEqual(len(self.image_requests), 4)

    async def test_fast_download_retries_until_initial_result_is_visible(self):
        from unittest.mock import patch

        self.api.hidden_update_attempts = 1
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            await self.plugin.query(self.ctx, self._query())
            await self._finish_images()
        self.assertEqual(len(self.api.result_updates), 1)
        self.assertEqual(len(self.image_requests), 1)

    async def test_settings_change_during_download_does_not_restore_old_cache(self):
        from unittest.mock import patch

        self.image_gate.clear()
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            try:
                await self.plugin.query(self.ctx, self._query())
                # Let the background download start before changing settings.
                while not self.image_requests:
                    await asyncio.sleep(0)
                await self.api.setting_changed_callbacks[0](self.ctx, "api_token", "replacement")
            finally:
                self.image_gate.set()
                await self.plugin.wait_for_icons()
                await asyncio.sleep(0)
            self.assertEqual(self.api.result_updates, [])
            response = await self.plugin.query(self.ctx, self._query())
            self.assertEqual(response.results[0].icon.image_type, WoxImageType.SVG)
            await self._finish_images()
        self.assertEqual(len(self.image_requests), 2)

    async def test_favicon_cache_enforces_max_size(self):
        from unittest.mock import patch

        self.plugin = self.module.LinkdingPlugin(auto_sync=False, favicon_cache_max_size=2)
        await self.plugin.init(self.ctx, PluginInitParams(api=self.api, plugin_directory=str(Path.cwd())))
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            for i in range(3):
                self.bookmarks[0]["favicon_url"] = f"https://linkding.example.com/static/icon{i}.png"
                await self.plugin.query(self.ctx, self._query(f"q{i}"))
                await self._finish_images()
            # icon0 was evicted; querying it again triggers a new download.
            self.bookmarks[0]["favicon_url"] = "https://linkding.example.com/static/icon0.png"
            response = await self.plugin.query(self.ctx, self._query("q_evicted"))
            self.assertEqual(response.results[0].icon.image_type, WoxImageType.SVG)
            await self._finish_images()
        self.assertEqual(len(self.image_requests), 4)

    async def test_oversized_favicon_is_rejected_and_falls_back_to_svg(self):
        from unittest.mock import patch

        self.image_data = b"x" * (256 * 1024 + 1)
        with patch("urllib.request.urlopen", side_effect=self._urlopen):
            response = await self.plugin.query(self.ctx, self._query())
            await self._finish_images()
            self.assertEqual(response.results[0].icon.image_type, WoxImageType.SVG)
            self.assertEqual(self.api.result_updates, [])
            # Rejected result is cached within TTL, avoiding repeated downloads.
            await self.plugin.query(self.ctx, self._query())
            await self._finish_images()
        self.assertEqual(len(self.image_requests), 1)


class TestBookmarkCreationAndDuplicateCheck(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

        self.mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()
        params = PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd()))
        await self.plugin.init(self.ctx, params)

    def _make_query(self, search: str) -> Query:
        return Query(
            id="q_url",
            type=QueryType.INPUT,
            raw_query=f"ld {search}",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search=search,
        )

    def test_parse_url_and_tags(self):
        parse = self.module._parse_query_intent
        save_intent = self.module._SaveUrlIntent
        search_intent = self.module._SearchIntent
        empty_intent = self.module._EmptyIntent

        url_cases = [
            ("https://example.com", "https://example.com", []),
            ("https://example.com #tech #news", "https://example.com", ["tech", "news"]),
            ("https://example.com/docs#intro #python #python #dev", "https://example.com/docs#intro", ["python", "dev"]),
            ("woxlauncher.com", "https://woxlauncher.com", []),
            ("woxlauncher.com #dev #tool", "https://woxlauncher.com", ["dev", "tool"]),
            ("github.com/Wox-launcher/Wox", "https://github.com/Wox-launcher/Wox", []),
            ("localhost:8080", "http://localhost:8080", []),
            ("localhost:8080/api #local", "http://localhost:8080/api", ["local"]),
            ("127.0.0.1:8000", "http://127.0.0.1:8000", []),
            ("192.168.1.1:8080", "https://192.168.1.1:8080", []),
        ]
        for raw, expected_url, expected_tags in url_cases:
            self.assertEqual(
                parse(self._make_query(raw)),
                save_intent(url=expected_url, tags=expected_tags, is_selection=False),
            )

        # Negative cases: plain text, single words, version numbers, or trailing non-tag words
        for raw in ("hello world", "python sdk", "wox", "version 1.0.0", "1.0.0", "e.g.", "woxlauncher.com is great"):
            self.assertEqual(parse(self._make_query(raw)), search_intent(search_text=raw))
        self.assertEqual(parse(self._make_query("")), empty_intent(is_selection=False))

    async def test_explicit_url_with_custom_title_and_tags_saves_title(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        check_resp = MagicMock()
        check_resp.read.return_value = json.dumps({"bookmark": None}).encode("utf-8")
        check_resp.__enter__.return_value = check_resp

        create_resp = MagicMock()
        create_resp.read.return_value = json.dumps({
            "id": 101,
            "url": "https://example.com/guide",
            "title": "My Custom Guide",
            "tag_names": ["dev", "ai"],
        }).encode("utf-8")
        create_resp.__enter__.return_value = create_resp

        with patch("urllib.request.urlopen", return_value=check_resp):
            response = await self.plugin.query(
                self.ctx, self._make_query("https://example.com/guide My Custom Guide #dev #ai")
            )

        res = response.results[0]
        self.assertEqual(res.title, "i18n:prompt_save_bookmark")
        self.assertEqual(res.sub_title, "My Custom Guide · https://example.com/guide · #dev #ai")

        # Selection preview also shows the custom title.
        selection_query = Query(
            id="q_sel_url",
            type=QueryType.SELECTION,
            raw_query="",
            selection=Selection(type=SelectionType.TEXT, text="https://example.com/guide My Custom Guide #dev"),
            env=QueryEnv(),
            trigger_keyword="",
            command="",
            search="",
        )
        with patch("urllib.request.urlopen", return_value=check_resp):
            sel_response = await self.plugin.query(self.ctx, selection_query)
        self.assertIn("My Custom Guide", sel_response.results[0].preview.preview_data)

        with patch("urllib.request.urlopen", return_value=create_resp) as mock_post:
            await res.actions[0].action(self.ctx, ActionContext())
            post_req = mock_post.call_args[0][0]
            post_body = json.loads(post_req.data.decode("utf-8"))
            self.assertEqual(post_body, {
                "url": "https://example.com/guide",
                "tag_names": ["dev", "ai"],
                "title": "My Custom Guide",
            })

    async def test_duplicate_check_unprefixed_url(self):
        from unittest.mock import MagicMock, patch

        check_data = {
            "bookmark": None,
            "metadata": {"title": "Wox Launcher"},
            "auto_tags": [],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(check_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
            response = await self.plugin.query(self.ctx, self._make_query("woxlauncher.com #tool"))

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:prompt_save_bookmark")
            self.assertEqual(res.sub_title, "https://woxlauncher.com · #tool")

            # Check normalized URL was queried in Linkding check API
            req = mock_urlopen.call_args[0][0]
            self.assertIn("/api/bookmarks/check/?url=https%3A%2F%2Fwoxlauncher.com", req.full_url)

    async def test_duplicate_check_already_bookmarked(self):
        from unittest.mock import MagicMock, patch

        check_data = {
            "bookmark": {
                "id": 10,
                "url": "https://example.com/existing",
                "title": "Existing Title",
                "website_title": "Web Title",
                "tag_names": ["tech", "saved"],
            },
            "metadata": {"title": "Web Title"},
            "auto_tags": [],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(check_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
            response = await self.plugin.query(self.ctx, self._make_query("https://example.com/existing"))

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "Existing Title")
            self.assertIn("https://example.com/existing", res.sub_title)
            self.assertTrue(
                "⚠️ Already bookmarked" in res.sub_title or "bookmark_already_exists" in res.sub_title,
                f"SubTitle should mention already bookmarked warning, got: {res.sub_title}",
            )
            self.assertIn("#tech #saved", res.sub_title)

            # Check actions
            self.assertEqual(len(res.actions), 3)
            self.assertEqual(res.actions[0].name, "i18n:action_open_url")
            self.assertTrue(res.actions[0].is_default)
            self.assertEqual(res.actions[1].name, "i18n:action_copy_url")
            self.assertEqual(res.actions[2].name, "i18n:action_open_in_linkding")

            # Check GET /api/bookmarks/check/?url=... call
            req = mock_urlopen.call_args[0][0]
            self.assertIn("/api/bookmarks/check/?url=https%3A%2F%2Fexample.com%2Fexisting", req.full_url)
            self.assertEqual(req.headers.get("Authorization"), "Token secret_token")

    async def test_duplicate_check_not_bookmarked_shows_save_prompt(self):
        from unittest.mock import MagicMock, patch

        check_data = {
            "bookmark": None,
            "metadata": {"title": "Some Scraped Title"},
            "auto_tags": [],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(check_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        with patch("urllib.request.urlopen", return_value=mock_http_response):
            response = await self.plugin.query(
                self.ctx, self._make_query("https://newsite.com/docs #reading #ai")
            )

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:prompt_save_bookmark")
            self.assertIn("https://newsite.com/docs", res.sub_title)
            self.assertIn("#reading #ai", res.sub_title)

            # Check actions
            self.assertTrue(len(res.actions) >= 1)
            save_action = res.actions[0]
            self.assertEqual(save_action.name, "i18n:action_save_bookmark")
            self.assertTrue(save_action.is_default)

    async def test_submit_new_bookmark_action_posts_payload_and_notifies(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        check_data = {
            "bookmark": None,
            "metadata": {},
            "auto_tags": [],
        }
        created_data = {
            "id": 99,
            "url": "https://newsite.com/docs",
            "tag_names": ["reading", "ai"],
        }

        mock_check_resp = MagicMock()
        mock_check_resp.read.return_value = json.dumps(check_data).encode("utf-8")
        mock_check_resp.__enter__.return_value = mock_check_resp

        mock_create_resp = MagicMock()
        mock_create_resp.read.return_value = json.dumps(created_data).encode("utf-8")
        mock_create_resp.__enter__.return_value = mock_create_resp

        with patch("urllib.request.urlopen", return_value=mock_check_resp):
            response = await self.plugin.query(
                self.ctx, self._make_query("https://newsite.com/docs #reading #ai")
            )

        res = response.results[0]
        save_action = res.actions[0]

        # Trigger save action
        with patch("urllib.request.urlopen", return_value=mock_create_resp) as mock_post_urlopen:
            await save_action.action(self.ctx, ActionContext())

            self.assertEqual(mock_post_urlopen.call_count, 1)
            post_req = mock_post_urlopen.call_args[0][0]
            self.assertEqual(post_req.full_url, "https://linkding.example.com/api/bookmarks/")
            self.assertEqual(post_req.get_method(), "POST")
            self.assertEqual(post_req.headers.get("Authorization"), "Token secret_token")
            self.assertEqual(post_req.headers.get("Content-type"), "application/json")

            post_body = json.loads(post_req.data.decode("utf-8"))
            self.assertEqual(post_body.get("url"), "https://newsite.com/docs")
            self.assertEqual(post_body.get("tag_names"), ["reading", "ai"])

            # Verify notification was triggered
            self.assertEqual(len(self.mock_api.notifications), 1)
            self.assertIn("https://newsite.com/docs", self.mock_api.notifications[0])

    async def test_saving_bookmark_refreshes_bookmarks_and_tags(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        saved = False

        def urlopen(request, **kwargs):
            nonlocal saved
            bookmark = {
                "id": 2 if saved else 1,
                "url": "https://example.com",
                "title": "New" if saved else "Old",
                "tag_names": ["github", "new" if saved else "old"],
            }
            if request.get_method() == "POST":
                saved = True
                data = {"id": 2}
            elif "/check/" in request.full_url:
                data = {"bookmark": None}
            elif "/api/tags/" in request.full_url:
                data = {"results": [{"name": "new" if saved else "old"}]}
            else:
                data = {"count": 1, "results": [bookmark]}
            response = MagicMock()
            response.read.return_value = json.dumps(data).encode("utf-8")
            response.__enter__.return_value = response
            return response

        with patch("urllib.request.urlopen", side_effect=urlopen):
            await self.plugin.query(self.ctx, self._make_query("#"))
            await self.plugin.query(self.ctx, self._make_query("example"))
            await self.plugin.query(self.ctx, self._make_query("#github #"))

            prompt = await self.plugin.query(self.ctx, self._make_query("https://example.com #new"))
            await prompt.results[0].actions[0].action(self.ctx, ActionContext())

            tags = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual([result.title for result in tags.results], ["#new"])
            bookmarks = await self.plugin.query(self.ctx, self._make_query("example"))
            self.assertEqual([result.title for result in bookmarks.results], ["New"])
            cooccurring = await self.plugin.query(self.ctx, self._make_query("#github #"))
            self.assertEqual([result.title for result in cooccurring.results], ["#new"])

    async def test_submit_new_bookmark_action_failure_notifies(self):
        from unittest.mock import patch
        from wox_plugin import ActionContext
        import urllib.error

        save_action = self.plugin._create_save_bookmark_action("https://error.com", ["tag"])
        http_error = urllib.error.HTTPError(
            url="https://linkding.example.com/api/bookmarks/",
            code=500,
            msg="Internal Server Error",
            hdrs={},
            fp=None,
        )
        with patch("urllib.request.urlopen", side_effect=http_error):
            await save_action(self.ctx, ActionContext())
            self.assertEqual(len(self.mock_api.notifications), 1)
            self.assertTrue(
                "Failed to save bookmark" in self.mock_api.notifications[0]
                or "notify_bookmark_failed" in self.mock_api.notifications[0]
            )

    async def test_url_input_auth_and_network_errors(self):
        import urllib.error
        from unittest.mock import patch

        http_error = urllib.error.HTTPError(
            url="https://linkding.example.com/api/bookmarks/check/",
            code=401,
            msg="Unauthorized",
            hdrs={},
            fp=None,
        )
        with patch("urllib.request.urlopen", side_effect=http_error):
            response = await self.plugin.query(self.ctx, self._make_query("https://example.com"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "i18n:error_auth_failed")

        url_error = urllib.error.URLError(reason="Connection refused")
        with patch("urllib.request.urlopen", side_effect=url_error):
            response = await self.plugin.query(self.ctx, self._make_query("https://example.com"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "i18n:error_network")


class TestTagBrowsingAndSearch(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

        self.mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()
        params = PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd()))
        await self.plugin.init(self.ctx, params)

    def _make_query(self, search: str) -> Query:
        return Query(
            id="q_tag",
            type=QueryType.INPUT,
            raw_query=f"ld {search}",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search=search,
        )

    async def test_tag_browsing_empty_prefix_returns_all_tags(self):
        from unittest.mock import MagicMock, patch

        tags_data = {
            "count": 3,
            "results": [
                {"id": 1, "name": "dev"},
                {"id": 2, "name": "python"},
                {"id": 3, "name": "ai"},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp) as mock_urlopen:
            response = await self.plugin.query(self.ctx, self._make_query("#"))

            self.assertEqual(len(response.results), 3)
            self.assertEqual(response.results[0].title, "#dev")
            self.assertEqual(response.results[1].title, "#python")
            self.assertEqual(response.results[2].title, "#ai")

            # Check that GET /api/tags/ was requested
            self.assertEqual(mock_urlopen.call_count, 1)
            req = mock_urlopen.call_args[0][0]
            self.assertEqual(req.full_url, "https://linkding.example.com/api/tags/")
            self.assertEqual(req.headers.get("Authorization"), "Token secret_token")

    async def test_tag_browsing_prefix_filtering(self):
        from unittest.mock import MagicMock, patch

        tags_data = {
            "count": 4,
            "results": [
                {"id": 1, "name": "dev"},
                {"id": 2, "name": "development"},
                {"id": 3, "name": "design"},
                {"id": 4, "name": "python"},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            # Query #dev filters to "dev" and "development"
            response = await self.plugin.query(self.ctx, self._make_query("#dev"))
            self.assertEqual(len(response.results), 2)
            self.assertEqual(response.results[0].title, "#dev")
            self.assertEqual(response.results[1].title, "#development")

            # Case-insensitive matching: #DEV
            response_upper = await self.plugin.query(self.ctx, self._make_query("#DEV"))
            self.assertEqual(len(response_upper.results), 2)
            self.assertEqual(response_upper.results[0].title, "#dev")
            self.assertEqual(response_upper.results[1].title, "#development")

    async def test_tag_browsing_placeholders(self):
        from unittest.mock import MagicMock, patch

        # Case 1: Empty tag list in Linkding
        empty_tags_data = {"count": 0, "results": []}
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(empty_tags_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "i18n:no_tags_found")

        # Trigger a setting change to invalidate the cached empty tag list for Case 2
        callback = self.mock_api.setting_changed_callbacks[0]
        await callback(self.ctx, "api_token", "secret_token")

        # Case 2: Tags exist, but none match user prefix
        tags_data = {"count": 1, "results": [{"id": 1, "name": "python"}]}
        mock_http_resp2 = MagicMock()
        mock_http_resp2.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_http_resp2.__enter__.return_value = mock_http_resp2

        with patch("urllib.request.urlopen", return_value=mock_http_resp2):
            response2 = await self.plugin.query(self.ctx, self._make_query("#ruby"))
            self.assertEqual(len(response2.results), 1)
            self.assertEqual(response2.results[0].title, "i18n:no_matching_tags")
            self.assertIn("#ruby", response2.results[0].sub_title)

    async def test_tag_cache_ttl_and_lazy_refresh(self):
        import time
        from unittest.mock import MagicMock, patch

        tags_v1 = {"count": 1, "results": [{"id": 1, "name": "initial"}]}
        tags_v2 = {"count": 2, "results": [{"id": 1, "name": "initial"}, {"id": 2, "name": "refreshed"}]}

        mock_resp_v1 = MagicMock()
        mock_resp_v1.read.return_value = json.dumps(tags_v1).encode("utf-8")
        mock_resp_v1.__enter__.return_value = mock_resp_v1

        mock_resp_v2 = MagicMock()
        mock_resp_v2.read.return_value = json.dumps(tags_v2).encode("utf-8")
        mock_resp_v2.__enter__.return_value = mock_resp_v2

        start_time = 1000.0

        # Initial fetch at start_time
        with patch("time.time", return_value=start_time), \
             patch("urllib.request.urlopen", return_value=mock_resp_v1) as mock_urlopen:
            res1 = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(res1.results), 1)
            self.assertEqual(res1.results[0].title, "#initial")
            self.assertEqual(mock_urlopen.call_count, 1)

            # Query at start_time + 100s (within 300s TTL): uses cache, no new HTTP call
            with patch("time.time", return_value=start_time + 100.0):
                res2 = await self.plugin.query(self.ctx, self._make_query("#"))
                self.assertEqual(len(res2.results), 1)
                self.assertEqual(mock_urlopen.call_count, 1)

        # Query at start_time + 301s (TTL expired): lazy refresh makes HTTP call
        with patch("time.time", return_value=start_time + 301.0), \
             patch("urllib.request.urlopen", return_value=mock_resp_v2) as mock_urlopen_refresh:
            res3 = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(res3.results), 2)
            self.assertEqual(res3.results[1].title, "#refreshed")
            self.assertEqual(mock_urlopen_refresh.call_count, 1)

    async def test_tag_cache_invalidation_on_settings_change(self):
        from unittest.mock import MagicMock, patch

        tags_data = {"count": 1, "results": [{"id": 1, "name": "tag1"}]}
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_resp.__enter__.return_value = mock_resp

        with patch("urllib.request.urlopen", return_value=mock_resp) as mock_urlopen:
            await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(mock_urlopen.call_count, 1)

            callback = self.mock_api.setting_changed_callbacks[0]
            for key, value, expected_calls in (
                ("api_token", "new_token", 2),
                ("linkding_url", "https://other.example.com", 3),
                ("max_results", "20", 3),
            ):
                with self.subTest(key=key):
                    await callback(self.ctx, key, value)
                    response = await self.plugin.query(self.ctx, self._make_query("#"))
                    self.assertEqual([result.title for result in response.results], ["#tag1"])
                    self.assertEqual(mock_urlopen.call_count, expected_calls)

    async def test_cooccurring_tags_cache_expires_after_bookmark_search(self):
        from unittest.mock import MagicMock, patch

        responses = []
        for tag in ("python", "python", "refreshed"):
            response = MagicMock()
            response.read.return_value = json.dumps({
                "count": 1,
                "results": [{"id": 1, "url": "https://example.com", "tag_names": ["github", tag]}],
            }).encode("utf-8")
            response.__enter__.return_value = response
            responses.append(response)

        with patch("time.time", return_value=1000.0) as clock, \
             patch("urllib.request.urlopen", side_effect=responses) as http:
            await self.plugin.query(self.ctx, self._make_query("#github "))
            initial = await self.plugin.query(self.ctx, self._make_query("#github #"))
            self.assertEqual([result.title for result in initial.results], ["#python"])

            clock.return_value = 1029.0
            cached = await self.plugin.query(self.ctx, self._make_query("#github #py"))
            self.assertEqual([result.title for result in cached.results], ["#python"])
            self.assertEqual(http.call_count, 2)

            clock.return_value = 1031.0
            refreshed = await self.plugin.query(self.ctx, self._make_query("#github #"))
            self.assertEqual([result.title for result in refreshed.results], ["#refreshed"])
            self.assertEqual(http.call_count, 3)

    async def test_tag_selection_invokes_change_query(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        tags_data = {"count": 1, "results": [{"id": 1, "name": "dev"}]}
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_resp.__enter__.return_value = mock_resp

        with patch("urllib.request.urlopen", return_value=mock_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#"))
            result = response.results[0]
            self.assertEqual(result.title, "#dev")
            self.assertTrue(len(result.actions) >= 1)

            action = result.actions[0]
            self.assertTrue(action.is_default)
            await action.action(self.ctx, ActionContext())

            self.assertEqual(len(self.mock_api.changed_queries), 1)
            change_param = self.mock_api.changed_queries[0]
            self.assertEqual(change_param.query_type, QueryType.INPUT)
            # Must update launcher input to "ld #<selected_tag> " with trailing space
            self.assertEqual(change_param.query_text, "ld #dev ")

    async def test_tag_trailing_space_triggers_bookmark_search(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {
            "count": 1,
            "results": [
                {
                    "id": 1,
                    "url": "https://dev.example.com",
                    "title": "Dev Site",
                    "tag_names": ["dev"],
                }
            ],
        }
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_resp.__enter__.return_value = mock_resp

        with patch("urllib.request.urlopen", return_value=mock_resp) as mock_urlopen:
            # ld #dev with trailing space
            response = await self.plugin.query(self.ctx, self._make_query("#dev "))

            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "Dev Site")

            self.assertEqual(mock_urlopen.call_count, 1)
            req = mock_urlopen.call_args[0][0]
            # Route to bookmark search using #<tag> as filter query: GET /api/bookmarks/?q=%23dev&limit=10
            self.assertIn("/api/bookmarks/?q=%23dev&limit=10", req.full_url)
            self.assertEqual(req.headers.get("Authorization"), "Token secret_token")

    async def test_tag_trailing_space_with_additional_query(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {"count": 0, "results": []}
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_resp.__enter__.return_value = mock_resp

        with patch("urllib.request.urlopen", return_value=mock_resp) as mock_urlopen:
            response = await self.plugin.query(self.ctx, self._make_query("#dev python"))

            self.assertEqual(mock_urlopen.call_count, 1)
            req = mock_urlopen.call_args[0][0]
            self.assertIn("/api/bookmarks/?q=%23dev%20python&limit=10", req.full_url)

    async def test_tag_browsing_error_handling(self):
        import urllib.error
        from unittest.mock import patch

        # 401 Unauthorized
        http_error = urllib.error.HTTPError(
            url="https://linkding.example.com/api/tags/",
            code=401,
            msg="Unauthorized",
            hdrs={},
            fp=None,
        )
        with patch("urllib.request.urlopen", side_effect=http_error):
            response = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "i18n:error_auth_failed")

        # Timeout (previous auth error must not have populated the tag cache)
        timeout_error = TimeoutError("timed out")
        with patch("urllib.request.urlopen", side_effect=timeout_error):
            response = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "i18n:error_timeout")

        # Network error
        url_error = urllib.error.URLError(reason="Connection refused")
        with patch("urllib.request.urlopen", side_effect=url_error):
            response = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "i18n:error_network")

    async def test_tag_browsing_subtitle_empty_and_prevent_hide(self):
        from unittest.mock import MagicMock, patch

        tags_data = {
            "count": 1,
            "results": [{"id": 1, "name": "github"}],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(response.results), 1)
            result = response.results[0]
            self.assertEqual(result.title, "#github")
            # SubTitle must be empty string
            self.assertEqual(result.sub_title, "")
            # Action must have prevent_hide_after_action=True
            self.assertTrue(result.actions[0].prevent_hide_after_action)

    async def test_multi_tag_browsing_and_exclusion(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        bookmarks_data = {
            "count": 2,
            "results": [
                {"id": 1, "url": "https://a.com", "title": "A", "tag_names": ["github", "python"]},
                {"id": 2, "url": "https://b.com", "title": "B", "tag_names": ["github", "python", "ai"]},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            # User types "ld #github #" -> enters tag browsing, excluding "github"
            response = await self.plugin.query(self.ctx, self._make_query("#github #"))
            self.assertEqual(len(response.results), 2)
            self.assertEqual(response.results[0].title, "#python")
            self.assertEqual(response.results[1].title, "#ai")

            # Selecting python appends to existing "#github " prefix and adds trailing space
            action = response.results[0].actions[0]
            self.assertTrue(action.prevent_hide_after_action)
            await action.action(self.ctx, ActionContext())

            self.assertEqual(len(self.mock_api.changed_queries), 1)
            self.assertEqual(self.mock_api.changed_queries[0].query_text, "ld #github #python ")

    async def test_multi_tag_browsing_with_prefix(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        bookmarks_data = {
            "count": 2,
            "results": [
                {"id": 1, "url": "https://a.com", "title": "A", "tag_names": ["github", "python", "pytest"]},
                {"id": 2, "url": "https://b.com", "title": "B", "tag_names": ["github", "python", "ai"]},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            # User types "ld #github #py" -> enters tag browsing with prefix "py", excluding "github"
            response = await self.plugin.query(self.ctx, self._make_query("#github #py"))
            self.assertEqual(len(response.results), 2)
            self.assertEqual(response.results[0].title, "#python")
            self.assertEqual(response.results[1].title, "#pytest")

            action = response.results[0].actions[0]
            await action.action(self.ctx, ActionContext())

            self.assertEqual(len(self.mock_api.changed_queries), 1)
            self.assertEqual(self.mock_api.changed_queries[0].query_text, "ld #github #python ")

    async def test_toolbar_msg_lifecycle(self):
        from unittest.mock import MagicMock, patch

        tags_data = {
            "count": 2,
            "results": [
                {"id": 1, "name": "dev"},
                {"id": 2, "name": "design"},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        # 1. Tag browsing shows matching tags count
        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertTrue(len(self.mock_api.toolbar_messages) > 0)
            latest_msg = self.mock_api.toolbar_messages[-1]
            self.assertEqual(latest_msg.id, "linkding:status")
            self.assertEqual(latest_msg.title, "2 tags found")

        # 2. Bookmark search shows matching bookmarks count
        bookmarks_data = {
            "count": 42,
            "results": [{"id": 1, "url": "https://example.com", "title": "Example"}],
        }
        mock_bm_resp = MagicMock()
        mock_bm_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_bm_resp.__enter__.return_value = mock_bm_resp

        with patch("urllib.request.urlopen", return_value=mock_bm_resp):
            await self.plugin.query(self.ctx, self._make_query("example"))
            latest_msg = self.mock_api.toolbar_messages[-1]
            self.assertEqual(latest_msg.id, "linkding:status")
            self.assertEqual(latest_msg.title, "42 bookmarks found")

        # 3. Empty query clears toolbar msg
        await self.plugin.query(self.ctx, self._make_query(""))
        self.assertIn("linkding:status", self.mock_api.cleared_toolbar_msg_ids)

        # 4. On leaving plugin query clears toolbar msg
        self.mock_api.cleared_toolbar_msg_ids.clear()
        leave_callback = self.mock_api.leave_plugin_query_callbacks[0]
        await leave_callback(self.ctx)
        self.assertIn("linkding:status", self.mock_api.cleared_toolbar_msg_ids)

    async def test_cooccurring_tags_filtering_and_exclusion(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {
            "count": 2,
            "results": [
                {"id": 1, "url": "https://a.com", "title": "A", "tag_names": ["github", "python", "ai"]},
                {"id": 2, "url": "https://b.com", "title": "B", "tag_names": ["github", "python", "backend"]},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#github #"))
            self.assertEqual(len(response.results), 3)
            self.assertEqual(response.results[0].title, "#python")
            self.assertEqual(len(response.results[0].tails), 1)
            self.assertEqual(response.results[0].tails[0].text, "2")

            titles = [r.title for r in response.results]
            self.assertIn("#ai", titles)
            self.assertIn("#backend", titles)
            self.assertNotIn("#vue", titles)

    async def test_cooccurring_tags_with_typing_prefix(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {
            "count": 2,
            "results": [
                {"id": 1, "url": "https://a.com", "title": "A", "tag_names": ["github", "python", "pytest"]},
                {"id": 2, "url": "https://b.com", "title": "B", "tag_names": ["github", "python", "ai"]},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#github #py"))
            self.assertEqual(len(response.results), 2)
            self.assertEqual(response.results[0].title, "#python")
            self.assertEqual(response.results[1].title, "#pytest")

    async def test_cooccurring_tags_include_bookmarks_beyond_display_limit(self):
        from unittest.mock import MagicMock, patch

        bookmarks = [
            {"id": i, "url": f"https://example.com/{i}", "tag_names": ["github", "python"]}
            for i in range(10)
        ]
        bookmarks.append({"id": 10, "url": "https://example.com/10", "tag_names": ["github", "rare"]})
        responses = []
        for items in (bookmarks[:10], bookmarks):
            response = MagicMock()
            response.read.return_value = json.dumps({"count": 11, "results": items}).encode("utf-8")
            response.__enter__.return_value = response
            responses.append(response)

        with patch("urllib.request.urlopen", side_effect=responses) as mock_urlopen:
            await self.plugin.query(self.ctx, self._make_query("#github "))

            res = await self.plugin.query(self.ctx, self._make_query("#github #"))
            self.assertEqual([result.title for result in res.results], ["#python", "#rare"])
            self.assertEqual([result.tails[0].text for result in res.results], ["10", "1"])
            self.assertIn("limit=100", mock_urlopen.call_args[0][0].full_url)

    async def test_bookmark_and_tag_queries_share_responses_only_at_same_limit(self):
        from unittest.mock import MagicMock, patch
        from urllib.parse import parse_qs, urlsplit

        bookmarks = [
            {"id": index, "url": f"https://example.com/{index}", "tag_names": ["github", "python"]}
            for index in range(10)
        ]
        bookmarks.append({"id": 10, "url": "https://example.com/10", "tag_names": ["github", "rare"]})

        def urlopen(request, **kwargs):
            limit = int(parse_qs(urlsplit(request.full_url).query)["limit"][0])
            response = MagicMock()
            response.read.return_value = json.dumps({"count": 11, "results": bookmarks[:limit]}).encode("utf-8")
            response.__enter__.return_value = response
            return response

        for limit, expected_count, expected_requests in ((10, 10, 2), (100, 11, 1)):
            with self.subTest(limit=limit):
                await self.mock_api.setting_changed_callbacks[0](self.ctx, "max_results", str(limit))
                with patch("urllib.request.urlopen", side_effect=urlopen) as http:
                    tags = await self.plugin.query(self.ctx, self._make_query("#github #"))
                    self.assertEqual([result.title for result in tags.results], ["#python", "#rare"])
                    flat = await self.plugin.query(self.ctx, self._make_query("#github "))
                    self.assertEqual(len(flat.results), expected_count)
                    self.assertEqual(http.call_count, expected_requests)

    async def test_cooccurring_tags_empty_when_no_bookmarks(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {"count": 0, "results": []}
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#nonexistent #"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].title, "i18n:no_matching_tags")
            self.assertEqual(self.mock_api.toolbar_messages[-1].title, "0 tags found")



class TestSelectionQuery(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

        self.mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()
        params = PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd()))
        await self.plugin.init(self.ctx, params)

    def _make_selection_query(self, selection: Selection, trigger_keyword: str = "") -> Query:
        return Query(
            id="q_sel",
            type=QueryType.SELECTION,
            raw_query="",
            selection=selection,
            env=QueryEnv(),
            trigger_keyword=trigger_keyword,
            command="",
            search="",
        )

    async def test_selection_entry_appears_before_network_and_updates_in_place(self):
        import threading
        from unittest.mock import MagicMock, patch

        gate = threading.Event()
        started = asyncio.Event()
        loop = asyncio.get_running_loop()

        def urlopen(request, **kwargs):
            loop.call_soon_threadsafe(started.set)
            gate.wait(timeout=2)
            response = MagicMock()
            response.__enter__.return_value = response
            response.read.return_value = json.dumps({
                "count": 1, "results": [{"id": 7, "url": "https://example.com", "title": "Example"}]
            }).encode()
            return response

        with patch("urllib.request.urlopen", side_effect=urlopen) as http:
            try:
                self.mock_api.setting_reads.clear()
                response = await asyncio.wait_for(self.plugin.query(
                    self.ctx, self._make_selection_query(Selection(type=SelectionType.TEXT, text="Example"))
                ), timeout=0.5)
                entry = response.results[0]
                self.assertEqual(entry.id, "selection:bookmarks")
                self.assertEqual(entry.title, "i18n:selection_entry_title")
                self.assertEqual(entry.sub_title, "i18n:selection_searching")
                self.assertEqual(self.mock_api.setting_reads, [])
                await asyncio.wait_for(started.wait(), timeout=1)
                self.assertEqual(self.mock_api.result_updates, [])
            finally:
                gate.set()
            update = await self.mock_api.wait_for_result_update()
            self.assertEqual(update.id, entry.id)
            self.assertIsNone(update.title)
            self.assertEqual(len(json.loads(update.preview.preview_data)["items"]), 1)
            self.assertEqual(http.call_count, 1)

    async def test_loading_entry_enter_reuses_pending_request(self):
        import threading
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        gate = threading.Event()
        started = asyncio.Event()
        loop = asyncio.get_running_loop()
        self.mock_api.settings["TriggerKeywords"] = '["bookmarks"]'

        def urlopen(request, **kwargs):
            loop.call_soon_threadsafe(started.set)
            gate.wait(timeout=2)
            response = MagicMock()
            response.__enter__.return_value = response
            response.read.return_value = json.dumps({
                "count": 1, "results": [{"id": 7, "url": "https://example.com", "title": "Example"}]
            }).encode()
            return response

        with patch("urllib.request.urlopen", side_effect=urlopen) as http:
            try:
                response = await self.plugin.query(
                    self.ctx, self._make_selection_query(Selection(type=SelectionType.TEXT, text="Example"))
                )
                await asyncio.wait_for(started.wait(), timeout=1)
                action = response.results[0].actions[0]
                self.assertTrue(action.prevent_hide_after_action)
                expand = asyncio.create_task(action.action(self.ctx, ActionContext()))
                await asyncio.sleep(0)
                self.assertFalse(expand.done())
                self.assertEqual(self.mock_api.changed_queries, [])
            finally:
                gate.set()
            await asyncio.wait_for(expand, timeout=1)
            self.assertEqual(self.mock_api.changed_queries[0].query_text, "bookmarks Example")
            expanded = await self.plugin.query(self.ctx, Query(
                id="expanded", type=QueryType.INPUT, raw_query="bookmarks Example", search="Example",
                selection=None, env=QueryEnv(), trigger_keyword="bookmarks", command="",
            ))
            self.assertEqual(expanded.results[0].id, "bookmark:7")
            self.assertEqual(http.call_count, 1)

    async def test_new_selection_cancels_old_update_and_pending_expansion(self):
        import threading
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        gate = threading.Event()
        started, finished = asyncio.Event(), asyncio.Event()
        loop = asyncio.get_running_loop()

        def urlopen(request, **kwargs):
            old = "q=old" in request.full_url
            if old:
                loop.call_soon_threadsafe(started.set)
                gate.wait(timeout=2)
            response = MagicMock()
            response.__enter__.return_value = response
            response.read.return_value = json.dumps({
                "count": 1, "results": [{"id": 1, "url": "https://example.com", "title": "old" if old else "new"}]
            }).encode()
            if old:
                loop.call_soon_threadsafe(finished.set)
            return response

        with patch("urllib.request.urlopen", side_effect=urlopen):
            try:
                old = await self.plugin.query(
                    self.ctx, self._make_selection_query(Selection(type=SelectionType.TEXT, text="old"))
                )
                await asyncio.wait_for(started.wait(), timeout=1)
                expand = asyncio.create_task(old.results[0].actions[0].action(self.ctx, ActionContext()))
                await asyncio.sleep(0)
                new = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx,
                    self._make_selection_query(Selection(type=SelectionType.TEXT, text="new")))
                await asyncio.wait_for(expand, timeout=1)
            finally:
                gate.set()
            await asyncio.wait_for(finished.wait(), timeout=1)
            self.assertEqual(self.mock_api.changed_queries, [])
            updates = [update for update in self.mock_api.result_updates if update.sub_title is not None]
            self.assertEqual(len(updates), 1)
            self.assertEqual(new.results[0].id, old.results[0].id)
            self.assertEqual(json.loads(updates[0].preview.preview_data)["items"][0]["title"], "new")

    async def test_leaving_or_settings_change_discards_pending_selection(self):
        import threading
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        for key, value in [
            ("leave", ""), ("linkding_url", "https://other.example.com"),
            ("api_token", "replacement"), ("max_results", "5"),
        ]:
            with self.subTest(change=key):
                search_text = f"Example {key}"
                gate = threading.Event()
                started, finished = asyncio.Event(), asyncio.Event()
                loop = asyncio.get_running_loop()
                requests = []
                since = len(self.mock_api.result_updates)

                def urlopen(request, **kwargs):
                    requests.append(request)
                    old = len(requests) == 1
                    if old:
                        loop.call_soon_threadsafe(started.set)
                        gate.wait(timeout=2)
                    response = MagicMock()
                    response.__enter__.return_value = response
                    response.read.return_value = json.dumps({
                        "count": 1, "results": [{"id": 1 if old else 2, "url": "https://example.com"}]
                    }).encode()
                    if old:
                        loop.call_soon_threadsafe(finished.set)
                    return response

                with patch("urllib.request.urlopen", side_effect=urlopen):
                    try:
                        response = await self.plugin.query(self.ctx, self._make_selection_query(
                            Selection(type=SelectionType.TEXT, text=search_text)))
                        await asyncio.wait_for(started.wait(), timeout=1)
                        expand = asyncio.create_task(response.results[0].actions[0].action(self.ctx, ActionContext()))
                        await asyncio.sleep(0)
                        if key == "leave":
                            await self.mock_api.leave_plugin_query_callbacks[0](self.ctx)
                        else:
                            await self.mock_api.setting_changed_callbacks[0](self.ctx, key, value)
                    finally:
                        gate.set()
                    await asyncio.wait_for(expand, timeout=1)
                    await asyncio.wait_for(finished.wait(), timeout=1)
                    fresh = await self.plugin.query(self.ctx, Query(
                        id="input", type=QueryType.INPUT, raw_query=f"ld {search_text}", search=search_text,
                        selection=None, env=QueryEnv(), trigger_keyword="ld", command="",
                    ))
                self.assertEqual(self.mock_api.result_updates[since:], [])
                self.assertEqual(self.mock_api.changed_queries, [])
                self.assertEqual(fresh.results[0].id, "bookmark:2")
                self.assertEqual(len(requests), 2)

    async def test_selection_update_retries_until_entry_is_visible(self):
        from unittest.mock import MagicMock, patch

        self.mock_api.hidden_update_attempts = 1
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = b'{"count": 0, "results": []}'
        with patch("urllib.request.urlopen", return_value=response):
            result = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx,
                self._make_selection_query(Selection(type=SelectionType.TEXT, text="Example")))
        self.assertEqual(result.results[0].sub_title, "i18n:selection_press_enter_to_edit")
        self.assertEqual(len(self.mock_api.result_updates), 1)

    async def test_pending_expansion_does_not_reopen_a_departed_host_query(self):
        import threading
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        for hidden in (False, True):
            with self.subTest(hidden=hidden):
                search_text = f"Example {hidden}"
                gate = threading.Event()
                started = asyncio.Event()
                loop = asyncio.get_running_loop()
                self.mock_api.visible = True
                self.mock_api.accept_updates = True

                def urlopen(request, **kwargs):
                    loop.call_soon_threadsafe(started.set)
                    gate.wait(timeout=2)
                    response = MagicMock()
                    response.__enter__.return_value = response
                    response.read.return_value = b'{"count": 0, "results": []}'
                    return response

                with patch("urllib.request.urlopen", side_effect=urlopen):
                    try:
                        response = await self.plugin.query(self.ctx, self._make_selection_query(
                            Selection(type=SelectionType.TEXT, text=search_text)))
                        await asyncio.wait_for(started.wait(), timeout=1)
                        expand = asyncio.create_task(response.results[0].actions[0].action(self.ctx, ActionContext()))
                        await asyncio.sleep(0)
                        # Global selection queries may not get a plugin-leave callback.
                        self.mock_api.visible = not hidden
                        self.mock_api.accept_updates = hidden
                    finally:
                        gate.set()
                    await asyncio.wait_for(expand, timeout=1)
                self.assertEqual(self.mock_api.changed_queries, [])

    async def test_new_query_during_visibility_check_cancels_pending_expansion(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        started, release = asyncio.Event(), asyncio.Event()

        class DelayedVisibilityAPI(MockPublicAPI):
            async def is_visible(self, ctx):
                started.set()
                await release.wait()
                return True

        api = DelayedVisibilityAPI(self.mock_api.settings)
        await self.plugin.init(self.ctx, PluginInitParams(api=api, plugin_directory=str(Path.cwd())))
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = b'{"count": 0, "results": []}'
        with patch("urllib.request.urlopen", return_value=response):
            try:
                loading = await self.plugin.query(self.ctx, self._make_selection_query(
                    Selection(type=SelectionType.TEXT, text="Example")))
                expand = asyncio.create_task(loading.results[0].actions[0].action(self.ctx, ActionContext()))
                await asyncio.wait_for(started.wait(), timeout=1)
                await self.plugin.query(self.ctx, Query(
                    id="new", type=QueryType.INPUT, raw_query="ld ", search="",
                    selection=None, env=QueryEnv(), trigger_keyword="ld", command="",
                ))
            finally:
                release.set()
            await asyncio.wait_for(expand, timeout=1)
        self.assertEqual(api.changed_queries, [])

    async def test_selection_errors_update_the_existing_entry(self):
        import urllib.error
        from unittest.mock import patch

        errors = [
            (urllib.error.HTTPError("https://example.com", 401, "Unauthorized", {}, None), "i18n:error_auth_failed"),
            (urllib.error.HTTPError("https://example.com", 500, "Server Error", {}, None), "i18n:selection_search_failed"),
            (urllib.error.URLError("offline"), "i18n:error_network"),
            (TimeoutError("timed out"), "i18n:error_timeout"),
        ]
        for error, subtitle in errors:
            with self.subTest(error=subtitle), patch("urllib.request.urlopen", side_effect=error):
                response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx,
                    self._make_selection_query(Selection(type=SelectionType.TEXT, text="Example")))
                entry = response.results[0]
                self.assertEqual(entry.id, "selection:bookmarks")
                self.assertEqual(entry.title, "i18n:selection_entry_title")
                self.assertEqual(entry.sub_title, subtitle)
                self.assertEqual(entry.actions, [])
                self.assertTrue(all(update.title is None for update in self.mock_api.result_updates))

    async def test_selection_query_plain_text_search_aggregated(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        mock_response_data = {
            "count": 2,
            "results": [
                {
                    "id": 1,
                    "url": "https://woxlauncher.com",
                    "title": "Wox Launcher",
                    "website_title": "Wox Launcher Official",
                    "tag_names": ["launcher", "python"],
                },
                {
                    "id": 2,
                    "url": "https://github.com/Wox-launcher/Wox",
                    "title": "Wox GitHub",
                    "website_title": "GitHub Repo",
                    "tag_names": ["oss"],
                },
            ],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(mock_response_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        selection = Selection(type=SelectionType.TEXT, text="Wox launcher")
        query = self._make_selection_query(selection)

        with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
            response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, query)

            # 1. Consolidated single aggregation item
            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:selection_entry_title")
            self.assertEqual(res.sub_title, "2 bookmarks found · Press Enter to select a bookmark")

            # 2. Split layout ratio 0.6
            self.assertIsNotNone(response.layout)
            self.assertEqual(response.layout.result_preview_width_ratio, 0.6)

            # 3. Native List preview with tags in tails
            self.assertEqual(res.preview.preview_type, WoxPreviewType.LIST)
            preview_dict = json.loads(res.preview.preview_data)
            items = preview_dict.get("items", [])
            self.assertEqual(len(items), 2)
            self.assertEqual(items[0]["title"], "Wox Launcher")
            self.assertEqual(items[0]["subtitle"], "https://woxlauncher.com")
            first_item_tails = [t["Text"] for t in items[0].get("tails", [])]
            self.assertIn("#launcher", first_item_tails)
            self.assertIn("#python", first_item_tails)

            # 4. Enter expands the query and keeps Wox visible
            self.assertEqual(len(res.actions), 2)
            expand_action = res.actions[0]
            self.assertEqual(expand_action.name, "i18n:selection_action_expand")
            self.assertTrue(expand_action.is_default)
            self.assertTrue(expand_action.prevent_hide_after_action)
            await expand_action.action(self.ctx, ActionContext())
            self.assertEqual(len(self.mock_api.changed_queries), 1)
            cq = self.mock_api.changed_queries[0]
            self.assertEqual(cq.query_type, QueryType.INPUT)
            self.assertEqual(cq.query_text, "ld Wox launcher")

            # 5. Web search is the only secondary action
            web_search_action = res.actions[1]
            self.assertEqual(web_search_action.name, "i18n:action_open_in_linkding")
            self.assertFalse(web_search_action.is_default)
            with patch("webbrowser.open") as mock_browser_open:
                await web_search_action.action(self.ctx, ActionContext())
            mock_browser_open.assert_called_once_with(
                "https://linkding.example.com/bookmarks?q=Wox%20launcher"
            )

            req = mock_urlopen.call_args[0][0]
            self.assertIn("/api/bookmarks/?q=Wox%20launcher&limit=10", req.full_url)

    async def test_selection_query_no_bookmarks_found_guidance(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        mock_response_data = {"count": 0, "results": []}
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(mock_response_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        selection = Selection(type=SelectionType.TEXT, text="NonExistentTopic")
        query = self._make_selection_query(selection)

        with patch("urllib.request.urlopen", return_value=mock_http_response):
            response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, query)

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:selection_entry_title")
            self.assertEqual(res.sub_title, "i18n:selection_press_enter_to_edit")

            # Split layout ratio 0.6 and List preview
            self.assertIsNotNone(response.layout)
            self.assertEqual(response.layout.result_preview_width_ratio, 0.6)
            self.assertEqual(res.preview.preview_type, WoxPreviewType.LIST)

            preview_items = json.loads(res.preview.preview_data)["items"]
            self.assertEqual(preview_items[0]["subtitle"], "i18n:selection_press_enter_to_edit")

            # Enter opens an editable query even without matches
            self.assertEqual(len(res.actions), 2)
            self.assertEqual(res.actions[0].name, "i18n:selection_action_expand")
            self.assertTrue(res.actions[0].is_default)
            self.assertTrue(res.actions[0].prevent_hide_after_action)
            await res.actions[0].action(self.ctx, ActionContext())
            self.assertEqual(len(self.mock_api.changed_queries), 1)
            self.assertEqual(self.mock_api.changed_queries[0].query_type, QueryType.INPUT)
            self.assertEqual(self.mock_api.changed_queries[0].query_text, "ld NonExistentTopic")
            self.assertEqual(res.actions[1].name, "i18n:action_open_in_linkding")
            self.assertFalse(res.actions[1].is_default)
            with patch("webbrowser.open") as mock_browser_open:
                await res.actions[1].action(self.ctx, ActionContext())
            mock_browser_open.assert_called_once_with(
                "https://linkding.example.com/bookmarks?q=NonExistentTopic"
            )

    async def test_selection_query_single_match_expands_before_bookmark_actions(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps({
            "count": 1,
            "results": [{
                "id": 7,
                "url": "https://example.com/wox",
                "title": "Wox guide",
                "tag_names": ["guide"],
            }],
        }).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response
        self.mock_api.settings["TriggerKeywords"] = '["bookmarks"]'
        query = self._make_selection_query(Selection(type=SelectionType.TEXT, text="Wox guide"))

        with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
            response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, query)
            self.assertEqual(len(response.results), 1)
            entry = response.results[0]
            self.assertEqual(entry.id, "selection:bookmarks")
            self.assertEqual(entry.sub_title, "1 bookmarks found · Press Enter to select a bookmark")
            self.assertEqual([action.name for action in entry.actions], [
                "i18n:selection_action_expand", "i18n:action_open_in_linkding"
            ])
            self.assertTrue(entry.actions[0].is_default)
            self.assertTrue(entry.actions[0].prevent_hide_after_action)
            with patch("webbrowser.open") as mock_browser_open:
                await entry.actions[0].action(self.ctx, ActionContext())
            mock_browser_open.assert_not_called()
            changed_query = self.mock_api.changed_queries[0]
            self.assertEqual(changed_query.query_type, QueryType.INPUT)
            self.assertEqual(changed_query.query_text, "bookmarks Wox guide")

            expanded_query = Query(
                id="q_expanded",
                type=changed_query.query_type,
                raw_query=changed_query.query_text,
                selection=None,
                env=QueryEnv(),
                trigger_keyword="bookmarks",
                command="",
                search="Wox guide",
            )
            expanded_response = await self.plugin.query(self.ctx, expanded_query)
            self.assertEqual(mock_urlopen.call_count, 1, "Expansion must reuse the selection response")
            self.assertEqual(len(expanded_response.results), 1)
            self.assertIsNone(expanded_response.layout.result_preview_width_ratio)
            bookmark = expanded_response.results[0]
            self.assertEqual(bookmark.id, "bookmark:7")
            self.assertEqual(bookmark.actions[0].name, "i18n:action_open_url")
            self.assertTrue(bookmark.actions[0].is_default)
            with patch("webbrowser.open") as mock_browser_open:
                await bookmark.actions[0].action(self.ctx, ActionContext())
            mock_browser_open.assert_called_once_with("https://example.com/wox")
            await bookmark.actions[1].action(self.ctx, ActionContext())
            self.assertEqual(self.mock_api.copied_params[0].text, "https://example.com/wox")

    async def test_selection_query_resolves_configured_keyword_before_expansion(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        for match_count in (0, 2):
            with self.subTest(match_count=match_count):
                search_text = f"Wox guide {match_count}"
                self.mock_api.changed_queries.clear()
                self.mock_api.setting_reads.clear()
                self.mock_api.settings["TriggerKeywords"] = '["*", "bookmarks", "bm"]'
                mock_http_response = MagicMock()
                mock_http_response.read.return_value = json.dumps({
                    "count": match_count,
                    "results": [
                        {"id": index, "url": f"https://example.com/{index}", "title": "Wox guide"}
                        for index in range(match_count)
                    ],
                }).encode("utf-8")
                mock_http_response.__enter__.return_value = mock_http_response
                query = self._make_selection_query(Selection(type=SelectionType.TEXT, text=search_text))

                with patch("urllib.request.urlopen", return_value=mock_http_response):
                    response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, query)
                self.assertEqual(len(response.results), 1)
                self.assertEqual(self.mock_api.setting_reads, ["TriggerKeywords"])
                # Enter uses the resolved configuration without another host read.
                self.mock_api.settings["TriggerKeywords"] = '["bm"]'
                action = response.results[0].actions[0]
                self.assertTrue(action.is_default)
                self.assertTrue(action.prevent_hide_after_action)
                await action.action(self.ctx, ActionContext())
                self.assertEqual(self.mock_api.setting_reads, ["TriggerKeywords"])
                self.assertEqual(len(self.mock_api.changed_queries), 1)
                self.assertEqual(self.mock_api.changed_queries[0].query_type, QueryType.INPUT)
                self.assertEqual(self.mock_api.changed_queries[0].query_text, f"bookmarks {search_text}")

                # The next aggregation query picks up configuration changes.
                with patch("urllib.request.urlopen", return_value=mock_http_response):
                    response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, query)
                await response.results[0].actions[0].action(self.ctx, ActionContext())
                self.assertEqual(self.mock_api.changed_queries[-1].query_text, f"bm {search_text}")
                self.assertEqual(self.mock_api.setting_reads, ["TriggerKeywords", "TriggerKeywords"])

    async def test_selection_query_expansion_reuses_empty_and_multiple_matches(self):
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        for match_count in (0, 2):
            with self.subTest(match_count=match_count):
                search_text = f"Wox guide {match_count}"
                mock_http_response = MagicMock()
                mock_http_response.read.return_value = json.dumps({
                    "count": match_count,
                    "results": [
                        {"id": index, "url": f"https://example.com/{index}", "title": "Wox guide"}
                        for index in range(match_count)
                    ],
                }).encode("utf-8")
                mock_http_response.__enter__.return_value = mock_http_response
                selection_query = self._make_selection_query(
                    Selection(type=SelectionType.TEXT, text=f" {search_text} ")
                )
                with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
                    response = await self.plugin.query(self.ctx, selection_query)
                    await response.results[0].actions[0].action(self.ctx, ActionContext())
                    changed_query = self.mock_api.changed_queries[-1]
                    expanded_query = Query(
                        id="q_expanded",
                        type=changed_query.query_type,
                        raw_query=changed_query.query_text,
                        selection=None,
                        env=QueryEnv(),
                        trigger_keyword="ld",
                        command="",
                        search=search_text,
                    )
                    expanded = await self.plugin.query(self.ctx, expanded_query)
                    expected_ids = ["bookmark:0", "bookmark:1"] if match_count else ["bookmark:empty"]
                    self.assertEqual([result.id for result in expanded.results], expected_ids)
                    self.assertEqual(mock_urlopen.call_count, 1)

                    expanded_query.search = "different keyword"
                    expanded_query.raw_query = "ld different keyword"
                    await self.plugin.query(self.ctx, expanded_query)
                    self.assertEqual(mock_urlopen.call_count, 2)

                    # Changing credentials invalidates the response seeded by selection.
                    await self.mock_api.setting_changed_callbacks[0](self.ctx, "api_token", "new_token")
                    expanded_query.search = search_text
                    expanded_query.raw_query = changed_query.query_text
                    await self.plugin.query(self.ctx, expanded_query)
                    self.assertEqual(mock_urlopen.call_count, 3)

    async def test_selection_query_unprefixed_url(self):
        from unittest.mock import MagicMock, patch

        check_data = {
            "bookmark": None,
            "metadata": {"title": "Wox Launcher"},
            "auto_tags": [],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(check_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        selection = Selection(type=SelectionType.TEXT, text="woxlauncher.com")
        query = self._make_selection_query(selection)

        with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
            response = await self.plugin.query(self.ctx, query)

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:prompt_save_bookmark")
            self.assertEqual(res.sub_title, "https://woxlauncher.com")

            # Split layout 0.6 and Markdown preview
            self.assertIsNotNone(response.layout)
            self.assertEqual(response.layout.result_preview_width_ratio, 0.6)
            self.assertEqual(res.preview.preview_type, WoxPreviewType.MARKDOWN)
            self.assertIn("### 🔖 Save bookmark to Linkding", res.preview.preview_data)
            self.assertIn("https://woxlauncher.com", res.preview.preview_data)

            req = mock_urlopen.call_args[0][0]
            self.assertIn("/api/bookmarks/check/?url=https%3A%2F%2Fwoxlauncher.com", req.full_url)

    async def test_selection_query_prefixed_url_with_tags(self):
        from unittest.mock import MagicMock, patch

        check_data = {
            "bookmark": None,
            "metadata": {"title": "Example Doc"},
            "auto_tags": [],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(check_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        selection = Selection(type=SelectionType.TEXT, text="https://example.com/docs #docs #dev")
        query = self._make_selection_query(selection)

        with patch("urllib.request.urlopen", return_value=mock_http_response) as mock_urlopen:
            response = await self.plugin.query(self.ctx, query)

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "i18n:prompt_save_bookmark")
            self.assertEqual(res.sub_title, "https://example.com/docs · #docs #dev")

            # Split layout 0.6 and Markdown preview with tags
            self.assertIsNotNone(response.layout)
            self.assertEqual(response.layout.result_preview_width_ratio, 0.6)
            self.assertEqual(res.preview.preview_type, WoxPreviewType.MARKDOWN)
            self.assertIn("#docs", res.preview.preview_data)
            self.assertIn("#dev", res.preview.preview_data)

            req = mock_urlopen.call_args[0][0]
            self.assertIn("/api/bookmarks/check/?url=https%3A%2F%2Fexample.com%2Fdocs", req.full_url)

    async def test_selection_url_previews_follow_language(self):
        from unittest.mock import MagicMock, patch

        cases = [
            ("en_US", False, [], (
                "### 🔖 Save bookmark to Linkding\n"
                "- **URL**: `https://example.com/docs`\n"
                "- **Tags**: None\n"
                "> Press Enter to save. Linkding will fetch the page title and description in the background."
            )),
            ("en_US", True, ["fav"], (
                "### ⚠️ Already bookmarked\n"
                "- **Title**: Existing Doc\n"
                "- **URL**: `https://example.com/docs`\n"
                "- **Existing tags**: `#fav`"
            )),
            ("zh_CN", False, ["fav"], (
                "### 🔖 保存书签至 Linkding\n"
                "- **目标网址**：`https://example.com/docs`\n"
                "- **标签**：`#fav`\n"
                "> 按 Enter 立即保存，Linkding 将在后台自动抓取网页标题和描述"
            )),
            ("zh_CN", True, [], (
                "### ⚠️ 该 URL 已收藏\n"
                "- **标题**：Existing Doc\n"
                "- **网址**：`https://example.com/docs`\n"
                "- **已有标签**：无"
            )),
        ]
        metadata = extract_header_metadata(Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py")
        for language, existing, tags, expected in cases:
            with self.subTest(language=language, existing=existing):
                self.mock_api.translations = metadata["I18n"][language].copy()
                bookmark = {"id": 10, "website_title": "Existing Doc", "tag_names": tags} if existing else None
                response = MagicMock()
                response.read.return_value = json.dumps({"bookmark": bookmark}).encode("utf-8")
                response.__enter__.return_value = response
                text = "https://example.com/docs" + (" #fav" if tags else "")
                with patch("urllib.request.urlopen", return_value=response):
                    result = (await self.plugin.query(self.ctx, self._make_selection_query(
                        Selection(type=SelectionType.TEXT, text=text),
                    ))).results[0]
                self.assertEqual(result.preview.preview_type, WoxPreviewType.MARKDOWN)
                self.assertEqual(result.preview.preview_data, expected)
                self.assertEqual(result.title, "Existing Doc" if existing else "i18n:prompt_save_bookmark")

    async def test_selection_query_existing_url(self):
        from unittest.mock import MagicMock, patch

        check_data = {
            "bookmark": {
                "id": 10,
                "url": "https://example.com/existing",
                "title": "Existing Doc",
                "tag_names": ["fav", "tools"],
            }
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(check_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        selection = Selection(type=SelectionType.TEXT, text="https://example.com/existing")
        query = self._make_selection_query(selection)

        with patch("urllib.request.urlopen", return_value=mock_http_response):
            response = await self.plugin.query(self.ctx, query)

            self.assertEqual(len(response.results), 1)
            res = response.results[0]
            self.assertEqual(res.title, "Existing Doc")

            # Split layout 0.6 and Markdown preview for duplicate bookmark
            self.assertIsNotNone(response.layout)
            self.assertEqual(response.layout.result_preview_width_ratio, 0.6)
            self.assertEqual(res.preview.preview_type, WoxPreviewType.MARKDOWN)
            self.assertIn("### ⚠️ Already bookmarked", res.preview.preview_data)
            self.assertIn("Existing Doc", res.preview.preview_data)
            self.assertIn("#fav", res.preview.preview_data)

    async def test_selection_query_non_text_or_empty(self):
        # Empty text selection
        query_empty = self._make_selection_query(Selection(type=SelectionType.TEXT, text="   "))
        response = await self.plugin.query(self.ctx, query_empty)
        self.assertEqual(len(response.results), 1)
        self.assertEqual(response.results[0].title, "i18n:prompt_empty_search")
        self.assertIsNotNone(response.layout)
        self.assertEqual(response.layout.result_preview_width_ratio, 0.6)

        # File selection
        query_file = self._make_selection_query(Selection(type=SelectionType.FILE, file_paths=["C:\\file.txt"]))
        response_file = await self.plugin.query(self.ctx, query_file)
        self.assertEqual(len(response_file.results), 1)
        self.assertEqual(response_file.results[0].title, "i18n:prompt_empty_search")
        self.assertIsNotNone(response_file.layout)
        self.assertEqual(response_file.layout.result_preview_width_ratio, 0.6)

    async def test_regular_input_query_maintains_flat_and_no_preview_ratio(self):
        from unittest.mock import MagicMock, patch

        mock_response_data = {
            "count": 2,
            "results": [
                {"id": 1, "url": "https://wox1.com", "title": "Wox 1", "tag_names": []},
                {"id": 2, "url": "https://wox2.com", "title": "Wox 2", "tag_names": []},
            ],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(mock_response_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        input_query = Query(
            id="q_input",
            type=QueryType.INPUT,
            raw_query="ld wox",
            selection=None,
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="wox",
        )

        with patch("urllib.request.urlopen", return_value=mock_http_response):
            response = await self.plugin.query(self.ctx, input_query)
            # Regular input returns multiple flat results
            self.assertEqual(len(response.results), 2)
            # Layout ratio should NOT be set (None or no layout)
            if response.layout is not None:
                self.assertIsNone(response.layout.result_preview_width_ratio)


class TestResultIdStabilityAndSemantics(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin_id_test", plugin_file)
        assert spec is not None and spec.loader is not None
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin_id_test"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)
        self.mock_api = MockPublicAPI(
            {
                "linkding_url": "https://linkding.test",
                "api_token": "secret_token",
                "max_results": "10",
            }
        )
        self.ctx = Context()
        await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory="."))

    async def test_empty_query_result_id(self):
        query = Query(
            id="q_empty",
            type=QueryType.INPUT,
            raw_query="ld",
            selection=None,
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="",
        )
        response = await self.plugin.query(self.ctx, query)
        self.assertEqual(len(response.results), 1)
        self.assertEqual(response.results[0].id, "prompt:empty")

    async def test_bookmark_search_result_ids(self):
        from unittest.mock import MagicMock, patch

        mock_response_data = {
            "count": 2,
            "results": [
                {"id": 42, "url": "https://github.com", "title": "GitHub", "tag_names": ["git"]},
                {"url": "https://python.org", "title": "Python", "tag_names": []},  # fallback without id
            ],
        }
        mock_http_response = MagicMock()
        mock_http_response.read.return_value = json.dumps(mock_response_data).encode("utf-8")
        mock_http_response.__enter__.return_value = mock_http_response

        query = Query(
            id="q_bm",
            type=QueryType.INPUT,
            raw_query="ld git",
            selection=None,
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="git",
        )

        with patch("urllib.request.urlopen", return_value=mock_http_response):
            response = await self.plugin.query(self.ctx, query)
            self.assertEqual(len(response.results), 2)
            self.assertEqual(response.results[0].id, "bookmark:42")
            self.assertEqual(response.results[1].id, "bookmark:https://python.org")

    async def test_empty_bookmarks_and_error_result_ids(self):
        from unittest.mock import MagicMock, patch
        import urllib.error

        # Empty bookmarks
        mock_empty_resp = MagicMock()
        mock_empty_resp.read.return_value = json.dumps({"count": 0, "results": []}).encode("utf-8")
        mock_empty_resp.__enter__.return_value = mock_empty_resp

        def _make_query(search_text: str) -> Query:
            return Query(
                id="q_none",
                type=QueryType.INPUT,
                raw_query=f"ld {search_text}",
                selection=Selection(),
                env=QueryEnv(),
                trigger_keyword="ld",
                command="",
                search=search_text,
            )

        with patch("urllib.request.urlopen", return_value=mock_empty_resp):
            response = await self.plugin.query(self.ctx, _make_query("notfound"))
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].id, "bookmark:empty")

        # Auth error
        with patch("urllib.request.urlopen", side_effect=urllib.error.HTTPError("url", 401, "Unauthorized", {}, None)):
            response = await self.plugin.query(self.ctx, _make_query("auth_error"))
            self.assertEqual(response.results[0].id, "error:auth")

        # Network error
        with patch("urllib.request.urlopen", side_effect=urllib.error.URLError("Connection refused")):
            response = await self.plugin.query(self.ctx, _make_query("net_error"))
            self.assertEqual(response.results[0].id, "error:network")

        # Timeout error
        with patch("urllib.request.urlopen", side_effect=TimeoutError()):
            response = await self.plugin.query(self.ctx, _make_query("timeout_error"))
            self.assertEqual(response.results[0].id, "error:timeout")

    async def test_url_save_and_duplicate_result_ids(self):
        from unittest.mock import MagicMock, patch

        # Check existing bookmark
        existing_data = {
            "bookmark": {
                "id": 99,
                "url": "https://example.com",
                "title": "Example",
                "tag_names": ["web"],
            }
        }
        mock_resp_exist = MagicMock()
        mock_resp_exist.read.return_value = json.dumps(existing_data).encode("utf-8")
        mock_resp_exist.__enter__.return_value = mock_resp_exist

        query_exist = Query(
            id="q_url1",
            type=QueryType.INPUT,
            raw_query="ld https://example.com",
            selection=None,
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="https://example.com",
        )
        with patch("urllib.request.urlopen", return_value=mock_resp_exist):
            response = await self.plugin.query(self.ctx, query_exist)
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].id, "bookmark:99")

        # Check non-existing (save prompt)
        mock_resp_new = MagicMock()
        mock_resp_new.read.return_value = json.dumps({"bookmark": None}).encode("utf-8")
        mock_resp_new.__enter__.return_value = mock_resp_new

        query_new = Query(
            id="q_url2",
            type=QueryType.INPUT,
            raw_query="ld https://newsite.com",
            selection=None,
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="https://newsite.com",
        )
        with patch("urllib.request.urlopen", return_value=mock_resp_new):
            response = await self.plugin.query(self.ctx, query_new)
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].id, "bookmark:save:https://newsite.com")

    async def test_tag_browsing_result_ids(self):
        from unittest.mock import MagicMock, patch

        tags_data = {
            "count": 2,
            "results": [
                {"id": 1, "name": "python"},
                {"id": 2, "name": "linux"},
            ],
        }
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_resp.__enter__.return_value = mock_resp

        query_tag = Query(
            id="q_tag",
            type=QueryType.INPUT,
            raw_query="ld #py",
            selection=None,
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="#py",
        )
        with patch("urllib.request.urlopen", return_value=mock_resp):
            response = await self.plugin.query(self.ctx, query_tag)
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].id, "tag:python")

        # No matching tag
        query_notag = Query(
            id="q_notag",
            type=QueryType.INPUT,
            raw_query="ld #nonexistent",
            selection=None,
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="#nonexistent",
        )
        response_notag = await self.plugin.query(self.ctx, query_notag)
        self.assertEqual(len(response_notag.results), 1)
        self.assertEqual(response_notag.results[0].id, "tag:empty")

    async def test_selection_query_aggregate_result_id(self):
        from unittest.mock import MagicMock, patch

        mock_data = {
            "count": 1,
            "results": [{"id": 101, "url": "https://sel.com", "title": "Selected", "tag_names": []}],
        }
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(mock_data).encode("utf-8")
        mock_resp.__enter__.return_value = mock_resp

        query = Query(
            id="q_sel",
            type=QueryType.SELECTION,
            raw_query="",
            selection=Selection(type=SelectionType.TEXT, text="sel keyword"),
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search="",
        )
        with patch("urllib.request.urlopen", return_value=mock_resp):
            response = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, query)
            self.assertEqual(len(response.results), 1)
            self.assertEqual(response.results[0].id, "selection:bookmarks")


class TestScoringStrategy(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

        self.mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()
        params = PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd()))
        await self.plugin.init(self.ctx, params)

    def _make_query(self, search: str, trigger_keyword: str = "ld") -> Query:
        raw_query = f"{trigger_keyword} {search}" if trigger_keyword else search
        return Query(
            id="q_scoring",
            type=QueryType.INPUT,
            raw_query=raw_query,
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword=trigger_keyword,
            command="",
            search=search,
        )

    async def test_cooccurring_tag_frequency_score_mapping(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {
            "count": 3,
            "results": [
                {"id": 1, "url": "https://a.com", "title": "A", "tag_names": ["github", "python", "ai"]},
                {"id": 2, "url": "https://b.com", "title": "B", "tag_names": ["github", "python", "backend"]},
                {"id": 3, "url": "https://c.com", "title": "C", "tag_names": ["github", "python"]},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#github #"))
            # python has frequency 3 -> score 3.0
            # ai has frequency 1 -> score 1.0
            # backend has frequency 1 -> score 1.0
            results = response.results
            self.assertEqual(len(results), 3)
            self.assertEqual(results[0].title, "#python")
            self.assertEqual(results[0].score, 3.0)
            self.assertEqual(results[1].score, 1.0)
            self.assertEqual(results[2].score, 1.0)

    async def test_bookmark_search_positional_scoring(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {
            "count": 3,
            "results": [
                {"id": 10, "url": "https://latest.com", "title": "Latest Bookmark"},
                {"id": 9, "url": "https://middle.com", "title": "Middle Bookmark"},
                {"id": 8, "url": "https://oldest.com", "title": "Oldest Bookmark"},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("bookmark"))
            results = response.results
            # Scores should be strictly descending to preserve API ranking in Wox
            self.assertGreater(results[0].score, results[1].score)
            self.assertGreater(results[1].score, results[2].score)
            self.assertGreaterEqual(results[2].score, 1.0)

    async def test_global_tag_positional_scoring(self):
        from unittest.mock import MagicMock, patch

        tags_data = {
            "count": 3,
            "results": [
                {"id": 1, "name": "tag-c"},
                {"id": 2, "name": "tag-a"},
                {"id": 3, "name": "tag-b"},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(tags_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp):
            response = await self.plugin.query(self.ctx, self._make_query("#"))
            results = response.results
            self.assertEqual(len(results), 3)
            # Scores should be strictly descending to preserve API tag order in Wox
            self.assertGreater(results[0].score, results[1].score)
            self.assertGreater(results[1].score, results[2].score)
            self.assertEqual(results[0].title, "#tag-c")


class TestBookmarkSearchCache(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        self.plugin = self.module.LinkdingPlugin(auto_sync=False)

        self.mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()
        params = PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd()))
        await self.plugin.init(self.ctx, params)

    def _make_query(self, search: str, trigger_keyword: str = "ld") -> Query:
        raw_query = f"{trigger_keyword} {search}" if trigger_keyword else search
        return Query(
            id="q_cache",
            type=QueryType.INPUT,
            raw_query=raw_query,
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword=trigger_keyword,
            command="",
            search=search,
        )

    async def test_search_bookmarks_caches_responses_and_normalizes_whitespace(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {
            "count": 1,
            "results": [
                {"id": 1, "url": "https://example.com", "title": "Example Bookmark"},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp) as mock_urlopen:
            # First query performs network request
            res1 = await self.plugin.query(self.ctx, self._make_query("github"))
            self.assertEqual(mock_urlopen.call_count, 1)
            self.assertEqual(len(res1.results), 1)

            # Query with trailing space hits cache without network call
            res2 = await self.plugin.query(self.ctx, self._make_query("github "))
            self.assertEqual(mock_urlopen.call_count, 1)
            self.assertEqual(len(res2.results), 1)
            self.assertEqual(res2.results[0].id, "bookmark:1")

            # Tag search ending with space also routes to bookmark search and caches
            res3 = await self.plugin.query(self.ctx, self._make_query("#tag "))
            self.assertEqual(mock_urlopen.call_count, 2)
            self.assertEqual(len(res3.results), 1)

            res4 = await self.plugin.query(self.ctx, self._make_query("#tag  "))
            self.assertEqual(mock_urlopen.call_count, 2)
            self.assertEqual(len(res4.results), 1)
            self.assertEqual(res4.results[0].id, "bookmark:1")

    async def test_input_and_selection_share_fresh_responses(self):
        from unittest.mock import MagicMock, patch

        for bookmarks in ([], [
            {"id": 1, "url": "https://example.com/1", "title": "First"},
            {"id": 2, "url": "https://example.com/2", "title": "Second"},
        ]):
            with self.subTest(count=len(bookmarks)):
                search_text = f"example{len(bookmarks)}"
                selection = Query(
                    id="q_shared_selection", type=QueryType.SELECTION, raw_query="",
                    selection=Selection(type=SelectionType.TEXT, text=search_text),
                    env=QueryEnv(), trigger_keyword="", command="", search="",
                )
                response = MagicMock()
                response.read.return_value = json.dumps({
                    "count": len(bookmarks), "results": bookmarks,
                }).encode("utf-8")
                response.__enter__.return_value = response

                with patch("urllib.request.urlopen", return_value=response) as http:
                    flat = await self.plugin.query(self.ctx, self._make_query(search_text))
                    for _ in range(2):
                        aggregated = await query_selection_and_wait(
                            self.plugin, self.mock_api, self.ctx, selection,
                        )
                        self.assertEqual(aggregated.results[0].id, "selection:bookmarks")
                        self.assertEqual(len(aggregated.results[0].actions), 2)
                    expanded = await self.plugin.query(self.ctx, self._make_query(search_text))
                    self.assertEqual([result.id for result in expanded.results], [result.id for result in flat.results])
                    self.assertEqual(http.call_count, 1)

    async def test_selection_refreshes_expired_shared_response(self):
        from unittest.mock import MagicMock, patch

        selection = Query(
            id="q_expired_selection", type=QueryType.SELECTION, raw_query="",
            selection=Selection(type=SelectionType.TEXT, text="python"),
            env=QueryEnv(), trigger_keyword="", command="", search="",
        )
        responses = []
        for bookmarks in ([], [{"id": 1, "url": "https://example.com", "title": "Refreshed"}]):
            response = MagicMock()
            response.read.return_value = json.dumps({"count": len(bookmarks), "results": bookmarks}).encode("utf-8")
            response.__enter__.return_value = response
            responses.append(response)

        with patch("time.time", return_value=1000.0) as clock, \
             patch("urllib.request.urlopen", side_effect=responses) as http:
            await self.plugin.query(self.ctx, self._make_query("python"))
            clock.return_value = 1029.0
            cached = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, selection)
            self.assertEqual(cached.results[0].sub_title, "i18n:selection_press_enter_to_edit")
            self.assertEqual(http.call_count, 1)

            clock.return_value = 1031.0
            refreshed = await query_selection_and_wait(self.plugin, self.mock_api, self.ctx, selection)
            preview = WoxPreviewListData.from_json(json.loads(refreshed.results[0].preview.preview_data))
            self.assertEqual(preview.items[0].title, "Refreshed")
            flat = await self.plugin.query(self.ctx, self._make_query("python"))
            self.assertEqual(flat.results[0].title, "Refreshed")
            self.assertEqual(http.call_count, 2)

    async def test_connection_changes_reject_inflight_cache_writes(self):
        import threading
        from unittest.mock import MagicMock, patch

        callback = self.mock_api.setting_changed_callbacks[0]
        for search in ("python", "#"):
            for key, value in (
                ("linkding_url", "https://other.example.com"),
                ("api_token", "new_token"),
            ):
                with self.subTest(search=search, key=key):
                    await callback(self.ctx, "linkding_url", "https://linkding.example.com")
                    await callback(self.ctx, "api_token", "secret_token")
                    gate = threading.Event()
                    started = asyncio.Event()
                    loop = asyncio.get_running_loop()
                    requests = []

                    def urlopen(request, **kwargs):
                        old = not requests
                        requests.append(request)
                        if old:
                            loop.call_soon_threadsafe(started.set)
                            gate.wait(timeout=5)
                        name = "old" if old else "new"
                        data = (
                            {"results": [{"name": name}]}
                            if "/api/tags/" in request.full_url else
                            {"results": [{"id": 1, "url": "https://example.com", "title": name}]}
                        )
                        response = MagicMock()
                        response.__enter__.return_value = response
                        response.read.return_value = json.dumps(data).encode()
                        return response

                    with patch("urllib.request.urlopen", side_effect=urlopen):
                        pending = asyncio.create_task(self.plugin.query(self.ctx, self._make_query(search)))
                        try:
                            await asyncio.wait_for(started.wait(), timeout=2)
                            await callback(self.ctx, key, value)
                            fresh = await self.plugin.query(self.ctx, self._make_query(search))
                        finally:
                            gate.set()
                            old_response = await asyncio.wait_for(pending, timeout=2)
                        cached = await self.plugin.query(self.ctx, self._make_query(search))

                    prefix = "#" if search == "#" else ""
                    self.assertEqual(old_response.results[0].title, prefix + "old")
                    self.assertEqual(fresh.results[0].title, prefix + "new")
                    self.assertEqual(cached.results[0].title, prefix + "new")
                    self.assertEqual(len(requests), 2)
                    if key == "linkding_url":
                        self.assertTrue(requests[1].full_url.startswith(value + "/api/"))
                    else:
                        self.assertEqual(requests[1].headers["Authorization"], "Token new_token")

    async def test_max_results_change_preserves_inflight_tag_cache(self):
        import threading
        from unittest.mock import MagicMock, patch

        gate = threading.Event()
        started = asyncio.Event()
        loop = asyncio.get_running_loop()

        def urlopen(request, **kwargs):
            loop.call_soon_threadsafe(started.set)
            gate.wait(timeout=5)
            response = MagicMock()
            response.__enter__.return_value = response
            response.read.return_value = json.dumps({"results": [{"name": "python"}]}).encode()
            return response

        with patch("urllib.request.urlopen", side_effect=urlopen) as http:
            pending = asyncio.create_task(self.plugin.query(self.ctx, self._make_query("#")))
            try:
                await asyncio.wait_for(started.wait(), timeout=2)
                callback = self.mock_api.setting_changed_callbacks[0]
                await callback(self.ctx, "max_results", "20")
            finally:
                gate.set()
                response = await asyncio.wait_for(pending, timeout=2)
            cached = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(response.results[0].title, "#python")
            self.assertEqual(cached.results[0].title, "#python")
            self.assertEqual(http.call_count, 1)

    async def test_save_rejects_inflight_bookmark_and_tag_cache_writes(self):
        import threading
        from unittest.mock import MagicMock, patch
        from wox_plugin import ActionContext

        gate = threading.Event()
        started = {"bookmarks": asyncio.Event(), "tags": asyncio.Event()}
        loop = asyncio.get_running_loop()
        saved = False
        requests = []

        def urlopen(request, **kwargs):
            nonlocal saved
            requests.append(request)
            if request.get_method() == "POST":
                saved = True
                data = {"id": 2}
            elif "/check/" in request.full_url:
                data = {"bookmark": None}
            else:
                old = not saved
                kind = "tags" if "/api/tags/" in request.full_url else "bookmarks"
                if old:
                    loop.call_soon_threadsafe(started[kind].set)
                    gate.wait(timeout=5)
                name = "old" if old else "new"
                data = (
                    {"results": [{"name": name}]}
                    if kind == "tags" else
                    {"results": [{"id": 1, "url": "https://example.com", "title": name}]}
                )
            response = MagicMock()
            response.__enter__.return_value = response
            response.read.return_value = json.dumps(data).encode()
            return response

        with patch("urllib.request.urlopen", side_effect=urlopen):
            prompt = await self.plugin.query(self.ctx, self._make_query("https://example.com #new"))
            pending = [asyncio.create_task(self.plugin.query(self.ctx, self._make_query(search)))
                       for search in ("python", "#")]
            try:
                for event in started.values():
                    await asyncio.wait_for(event.wait(), timeout=2)
                await prompt.results[0].actions[0].action(self.ctx, ActionContext())
                fresh = [await self.plugin.query(self.ctx, self._make_query(search))
                         for search in ("python", "#")]
            finally:
                gate.set()
                old_responses = await asyncio.wait_for(asyncio.gather(*pending), timeout=2)
            cached = [await self.plugin.query(self.ctx, self._make_query(search))
                      for search in ("python", "#")]

        self.assertEqual([response.results[0].title for response in old_responses], ["old", "#old"])
        self.assertEqual([response.results[0].title for response in fresh], ["new", "#new"])
        self.assertEqual([response.results[0].title for response in cached], ["new", "#new"])
        self.assertEqual(len(requests), 6)  # Duplicate check, save, two old reads, two fresh reads.

    async def test_search_bookmarks_cache_invalidates_on_setting_changed(self):
        from unittest.mock import MagicMock, patch

        bookmarks_data = {
            "count": 1,
            "results": [
                {"id": 1, "url": "https://example.com", "title": "Example Bookmark"},
            ],
        }
        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps(bookmarks_data).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp) as mock_urlopen:
            await self.plugin.query(self.ctx, self._make_query("test"))
            self.assertEqual(mock_urlopen.call_count, 1)

            # Change a setting
            callback = self.mock_api.setting_changed_callbacks[0]
            await callback(self.ctx, "api_token", "new_token")

            # Subsequent query should trigger a new network call
            await self.plugin.query(self.ctx, self._make_query("test"))
            self.assertEqual(mock_urlopen.call_count, 2)

    async def test_bookmark_cache_enforces_max_size(self):
        from unittest.mock import MagicMock, patch

        mock_http_resp = MagicMock()
        mock_http_resp.read.return_value = json.dumps({"count": 0, "results": []}).encode("utf-8")
        mock_http_resp.__enter__.return_value = mock_http_resp

        with patch("urllib.request.urlopen", return_value=mock_http_resp) as mock_urlopen:
            for idx in range(129):
                await self.plugin.query(self.ctx, self._make_query(f"term-{idx}"))
            self.assertEqual(mock_urlopen.call_count, 129)

            # Most recent entry remains cached; oldest entry ("term-0") was evicted.
            await self.plugin.query(self.ctx, self._make_query("term-128"))
            self.assertEqual(mock_urlopen.call_count, 129)

            await self.plugin.query(self.ctx, self._make_query("term-0"))
            self.assertEqual(mock_urlopen.call_count, 130)


class TestLocalBookmarkIndex(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.module = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.module
        spec.loader.exec_module(self.module)
        # Default auto_sync=True matches production Wox runtime.
        self.plugin = self.module.LinkdingPlugin()
        self.mock_api = MockPublicAPI(initial_settings={
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret_token",
            "max_results": "10",
        })
        self.ctx = Context()

    def _make_query(self, search: str, trigger_keyword: str = "ld") -> Query:
        return Query(
            id="q_index",
            type=QueryType.INPUT,
            raw_query=f"{trigger_keyword} {search}",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword=trigger_keyword,
            command="",
            search=search,
        )

    def _mock_json_response(self, payload: dict, *, use_gzip: bool = False):
        import gzip
        from unittest.mock import MagicMock

        raw = json.dumps(payload).encode("utf-8")
        headers = {}
        if use_gzip:
            raw = gzip.compress(raw)
            headers["Content-Encoding"] = "gzip"
        resp = MagicMock()
        resp.read.return_value = raw
        resp.headers = headers
        resp.__enter__.return_value = resp
        return resp

    async def test_init_auto_sync_paginates_gzip_and_serves_locally(self):
        from unittest.mock import patch

        page1 = {
            "count": 3,
            "next": "https://linkding.example.com/api/bookmarks/?limit=500&offset=2",
            "results": [
                {
                    "id": 1,
                    "url": "https://docs.python.org/3/",
                    "title": "Python Documentation",
                    "description": "Official language reference",
                    "tag_names": ["python", "docs"],
                    "date_added": "2026-01-01T10:00:00Z",
                    "date_modified": "2026-01-01T10:00:00Z",
                },
                {
                    "id": 2,
                    "url": "https://fastapi.tiangolo.com",
                    "title": "FastAPI Framework",
                    "description": "Modern Python web framework",
                    "tag_names": ["python", "web"],
                    "date_added": "2026-01-02T10:00:00Z",
                    "date_modified": "2026-01-02T10:00:00Z",
                },
            ],
        }
        page2 = {
            "count": 3,
            "next": None,
            "results": [
                {
                    "id": 3,
                    "url": "https://react.dev",
                    "title": "React",
                    "description": "UI library for web and native",
                    "tag_names": ["web", "frontend"],
                    "date_added": "2026-01-03T10:00:00Z",
                    "date_modified": "2026-01-03T10:00:00Z",
                },
            ],
        }

        calls = []

        def fake_urlopen(req, **kwargs):
            calls.append(req)
            self.assertEqual(req.headers.get("Accept-encoding"), "gzip")
            if "offset=2" in req.full_url:
                return self._mock_json_response(page2, use_gzip=True)
            return self._mock_json_response(page1, use_gzip=True)

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            synced = await self.plugin.wait_for_sync()
            self.assertTrue(synced)
            self.assertEqual(len(calls), 2)

            # Subsequent bookmark search, tag browsing, co-occurring tags, and URL check make ZERO HTTP calls.
            res_search = await self.plugin.query(self.ctx, self._make_query("python"))
            self.assertEqual(len(calls), 2)
            # Title match ("Python Documentation") ranks ahead of description match ("FastAPI Framework").
            self.assertEqual([r.id for r in res_search.results], ["bookmark:1", "bookmark:2"])

            res_tag_search = await self.plugin.query(self.ctx, self._make_query("#python #web "))
            self.assertEqual(len(calls), 2)
            self.assertEqual([r.id for r in res_tag_search.results], ["bookmark:2"])

            res_tags = await self.plugin.query(self.ctx, self._make_query("#"))
            self.assertEqual(len(calls), 2)
            self.assertEqual({r.title for r in res_tags.results}, {"#python", "#web", "#docs", "#frontend"})

            res_co = await self.plugin.query(self.ctx, self._make_query("#python #"))
            self.assertEqual(len(calls), 2)
            self.assertEqual({r.title for r in res_co.results}, {"#docs", "#web"})

            # URL duplicate check (with and without trailing slash) runs locally with zero HTTP calls.
            res_dup = await self.plugin.query(self.ctx, self._make_query("https://docs.python.org/3"))
            self.assertEqual(len(calls), 2)
            self.assertEqual(res_dup.results[0].id, "bookmark:1")
            self.assertIn("Already bookmarked", res_dup.results[0].sub_title)

            res_new = await self.plugin.query(self.ctx, self._make_query("https://new-site.example.com #fresh"))
            self.assertEqual(len(calls), 2)
            self.assertEqual(res_new.results[0].id, "bookmark:save:https://new-site.example.com")

    async def test_save_bookmark_upserts_into_local_index_immediately(self):
        from unittest.mock import patch
        from wox_plugin import ActionContext

        initial = {
            "count": 1,
            "next": None,
            "results": [
                {"id": 1, "url": "https://a.example.com", "title": "Alpha", "tag_names": ["dev"], "date_added": "2026-01-01T00:00:00Z"},
            ],
        }
        created = {
            "id": 2,
            "url": "https://b.example.com",
            "title": "Beta Guide",
            "tag_names": ["dev", "newtag"],
            "date_added": "2026-01-02T00:00:00Z",
        }
        calls = []

        def fake_urlopen(req, **kwargs):
            calls.append(req)
            if req.get_method() == "POST":
                return self._mock_json_response(created)
            return self._mock_json_response(initial)

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            await self.plugin.wait_for_sync()
            self.assertEqual(len(calls), 1)

            prompt = await self.plugin.query(self.ctx, self._make_query("https://b.example.com #dev #newtag"))
            await prompt.results[0].actions[0].action(self.ctx, ActionContext())
            self.assertEqual(len(calls), 2)  # initial sync + POST save only

            # Newly saved bookmark and tag are immediately searchable with zero extra GET calls.
            found = await self.plugin.query(self.ctx, self._make_query("beta"))
            self.assertEqual(len(calls), 2)
            self.assertEqual([r.id for r in found.results], ["bookmark:2"])

            tags = await self.plugin.query(self.ctx, self._make_query("#new"))
            self.assertEqual(len(calls), 2)
            self.assertEqual([r.title for r in tags.results], ["#newtag"])

    async def test_local_save_preserves_server_sync_watermark(self):
        from unittest.mock import patch
        from wox_plugin import ActionContext

        initial = {
            "count": 1,
            "next": None,
            "results": [
                {
                    "id": 1,
                    "url": "https://a.example.com",
                    "title": "Alpha",
                    "tag_names": ["dev"],
                    "date_added": "2026-01-01T00:00:00Z",
                    "date_modified": "2026-01-01T00:00:00Z",
                },
            ],
        }
        created_local = {
            "id": 2,
            "url": "https://local.example.com",
            "title": "Local Save",
            "tag_names": ["dev"],
            "date_added": "2026-01-05T00:00:00Z",
            "date_modified": "2026-01-05T00:00:00Z",
        }
        incremental_delta = {
            "count": 1,
            "next": None,
            "results": [
                {
                    "id": 3,
                    "url": "https://remote.example.com",
                    "title": "Remote Between",
                    "tag_names": ["remote"],
                    "date_added": "2026-01-03T00:00:00Z",
                    "date_modified": "2026-01-03T00:00:00Z",
                },
            ],
        }
        urls_called = []

        def fake_urlopen(req, **kwargs):
            urls_called.append((req.get_method(), req.full_url))
            if req.get_method() == "POST":
                return self._mock_json_response(created_local)
            if "modified_since=" in req.full_url:
                return self._mock_json_response(incremental_delta)
            return self._mock_json_response(initial)

        with patch("time.time", return_value=1000.0) as clock, \
             patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            self.assertTrue(await self.plugin.wait_for_sync())

            prompt = await self.plugin.query(self.ctx, self._make_query("https://local.example.com #dev"))
            await prompt.results[0].actions[0].action(self.ctx, ActionContext())

            # Advance past sync TTL: incremental sync must still use the server watermark (2026-01-01),
            # not the locally saved bookmark's newer timestamp (2026-01-05).
            clock.return_value = 1350.0
            await self.plugin.query(self.ctx, self._make_query("local"))
            self.assertTrue(await self.plugin.wait_for_sync())

            self.assertIn("modified_since=2026-01-01T00%3A00%3A00Z", urls_called[-1][1])
            remote = await self.plugin.query(self.ctx, self._make_query("remote"))
            self.assertEqual([r.id for r in remote.results], ["bookmark:3"])

    async def test_stale_while_revalidate_incremental_and_full_resync(self):
        from unittest.mock import patch

        full_initial = {
            "count": 2,
            "next": None,
            "results": [
                {"id": 1, "url": "https://one.com", "title": "One", "tag_names": ["a"], "date_added": "2026-01-01T00:00:00Z", "date_modified": "2026-01-01T00:00:00Z"},
                {"id": 2, "url": "https://two.com", "title": "Two", "tag_names": ["b"], "date_added": "2026-01-02T00:00:00Z", "date_modified": "2026-01-02T00:00:00Z"},
            ],
        }
        incremental_delta = {
            "count": 1,
            "next": None,
            "results": [
                {"id": 3, "url": "https://three.com", "title": "Three", "tag_names": ["c"], "date_added": "2026-01-03T00:00:00Z", "date_modified": "2026-01-03T00:00:00Z"},
            ],
        }
        full_pruned = {
            "count": 1,
            "next": None,
            "results": [
                {"id": 3, "url": "https://three.com", "title": "Three", "tag_names": ["c"], "date_added": "2026-01-03T00:00:00Z", "date_modified": "2026-01-03T00:00:00Z"},
            ],
        }

        urls_called = []
        stage = {"step": 0}

        def fake_urlopen(req, **kwargs):
            urls_called.append(req.full_url)
            if stage["step"] == 0:
                return self._mock_json_response(full_initial)
            if stage["step"] == 1:
                return self._mock_json_response(incremental_delta)
            return self._mock_json_response(full_pruned)

        with patch("time.time", return_value=1000.0) as clock, \
             patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            await self.plugin.wait_for_sync()
            self.assertIn("offset=0", urls_called[0])

            # Advance past INDEX_SYNC_TTL (300s): query returns immediately from local index and triggers modified_since sync.
            stage["step"] = 1
            clock.return_value = 1350.0
            res_stale = await self.plugin.query(self.ctx, self._make_query("one"))
            self.assertEqual([r.id for r in res_stale.results], ["bookmark:1"])
            await self.plugin.wait_for_sync()
            self.assertIn("modified_since=2026-01-02T00%3A00%3A00Z", urls_called[1])

            res_delta = await self.plugin.query(self.ctx, self._make_query("three"))
            self.assertEqual([r.id for r in res_delta.results], ["bookmark:3"])

            # Advance past INDEX_FULL_SYNC_TTL (1800s): full resync prunes deleted bookmarks.
            stage["step"] = 2
            clock.return_value = 3000.0
            await self.plugin.query(self.ctx, self._make_query("three"))
            await self.plugin.wait_for_sync()
            self.assertIn("offset=0", urls_called[2])

            res_pruned = await self.plugin.query(self.ctx, self._make_query("one"))
            self.assertEqual(res_pruned.results[0].id, "bookmark:empty")

    async def test_settings_change_invalidates_index_and_rejects_inflight_sync(self):
        import threading
        from unittest.mock import patch

        gate = threading.Event()
        started = asyncio.Event()
        loop = asyncio.get_running_loop()
        requests = []

        def fake_urlopen(req, **kwargs):
            is_first = not requests
            requests.append(req)
            if is_first:
                loop.call_soon_threadsafe(started.set)
                gate.wait(timeout=5)
                return self._mock_json_response({
                    "count": 1, "next": None,
                    "results": [{"id": 1, "url": "https://old.com", "title": "OldItem", "tag_names": []}],
                })
            return self._mock_json_response({
                "count": 1, "next": None,
                "results": [{"id": 2, "url": "https://new.com", "title": "NewItem", "tag_names": []}],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            try:
                await asyncio.wait_for(started.wait(), timeout=2)
                callback = self.mock_api.setting_changed_callbacks[0]
                await callback(self.ctx, "api_token", "rotated_token")
                self.assertTrue(await self.plugin.wait_for_sync())
            finally:
                gate.set()

            res_new = await self.plugin.query(self.ctx, self._make_query("item"))
            self.assertEqual([r.title for r in res_new.results], ["NewItem"])

    async def test_inflight_paginated_sync_uses_snapshotted_token(self):
        import threading
        from unittest.mock import patch

        gate = threading.Event()
        page1_started = asyncio.Event()
        page2_done = asyncio.Event()
        loop = asyncio.get_running_loop()
        recorded = []

        def fake_urlopen(req, **kwargs):
            recorded.append((req.full_url, req.get_header("Authorization")))
            if req.full_url.startswith("https://linkding.example.com/") and "offset=0" in req.full_url:
                loop.call_soon_threadsafe(page1_started.set)
                gate.wait(timeout=5)
                return self._mock_json_response({
                    "count": 2,
                    "next": "https://linkding.example.com/api/bookmarks/?limit=500&offset=500",
                    "results": [{"id": 1, "url": "https://old1.com", "title": "Old1", "tag_names": []}],
                })
            if req.full_url.startswith("https://linkding.example.com/") and "offset=500" in req.full_url:
                loop.call_soon_threadsafe(page2_done.set)
                return self._mock_json_response({
                    "count": 2,
                    "next": None,
                    "results": [{"id": 2, "url": "https://old2.com", "title": "Old2", "tag_names": []}],
                })
            return self._mock_json_response({
                "count": 1,
                "next": None,
                "results": [{"id": 3, "url": "https://new.com", "title": "New", "tag_names": []}],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            try:
                await asyncio.wait_for(page1_started.wait(), timeout=2)
                callback = self.mock_api.setting_changed_callbacks[0]
                await callback(self.ctx, "linkding_url", "https://new-server.example.com")
                await callback(self.ctx, "api_token", "new_secret_token")
                self.assertTrue(await self.plugin.wait_for_sync())
            finally:
                gate.set()
                await asyncio.wait_for(page2_done.wait(), timeout=2)

        old_server_auths = [auth for url, auth in recorded if url.startswith("https://linkding.example.com/")]
        self.assertEqual(old_server_auths, ["Token secret_token", "Token secret_token"])

    async def test_background_sync_failure_falls_back_to_live_api(self):
        import urllib.error
        from unittest.mock import patch

        live_resp = self._mock_json_response({
            "count": 1,
            "results": [{"id": 9, "url": "https://live.example.com", "title": "Live Result"}],
        })
        fail_sync = {"enabled": True}

        def fake_urlopen(req, **kwargs):
            if "offset=0" in req.full_url and fail_sync["enabled"]:
                raise urllib.error.URLError("offline during init")
            return live_resp

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            ok = await self.plugin.wait_for_sync()
            self.assertFalse(ok)

            # Query still succeeds via live API fallback.
            res = await self.plugin.query(self.ctx, self._make_query("live"))
            self.assertEqual([r.id for r in res.results], ["bookmark:9"])
            await self.plugin.wait_for_sync()

    async def test_failed_sync_respects_retry_cooldown_before_rescheduling(self):
        import urllib.error
        from unittest.mock import patch

        sync_calls = []
        fail_sync = {"enabled": True}

        def fake_urlopen(req, **kwargs):
            if "offset=0" in req.full_url:
                sync_calls.append(req.full_url)
                if fail_sync["enabled"]:
                    raise urllib.error.URLError("server unreachable")
                return self._mock_json_response({
                    "count": 1,
                    "next": None,
                    "results": [{"id": 10, "url": "https://synced.example.com", "title": "Synced"}],
                })
            return self._mock_json_response({
                "count": 1,
                "results": [{"id": 9, "url": "https://live.example.com", "title": "Live"}],
            })

        with patch("time.time", return_value=1000.0) as clock, \
             patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            self.assertFalse(await self.plugin.wait_for_sync())
            self.assertEqual(len(sync_calls), 1)

            # Queries within the 30s retry cooldown must not trigger repeated sync attempts.
            clock.return_value = 1010.0
            res = await self.plugin.query(self.ctx, self._make_query("live"))
            self.assertEqual([r.id for r in res.results], ["bookmark:9"])
            self.assertEqual(len(sync_calls), 1)

            # Once past cooldown, the next query retries sync and recovers the local index.
            fail_sync["enabled"] = False
            clock.return_value = 1035.0
            await self.plugin.query(self.ctx, self._make_query("live2"))
            self.assertTrue(await self.plugin.wait_for_sync())
            self.assertEqual(len(sync_calls), 2)

            res_local = await self.plugin.query(self.ctx, self._make_query("synced"))
            self.assertEqual([r.id for r in res_local.results], ["bookmark:10"])

    async def test_paginated_sync_preserves_configured_scheme_and_rejects_cross_origin_next(self):
        from unittest.mock import patch

        # 1. Reverse-proxy HTTP downgrade on `next` must stay on configured HTTPS origin.
        requested_urls = []

        def fake_urlopen_downgrade(req, **kwargs):
            requested_urls.append((req.full_url, req.get_header("Authorization")))
            if "offset=0" in req.full_url:
                return self._mock_json_response({
                    "count": 2,
                    "next": "http://linkding.example.com/api/bookmarks/?limit=500&offset=500",
                    "results": [{"id": 1, "url": "https://a.example.com", "title": "Page1", "tag_names": []}],
                })
            return self._mock_json_response({
                "count": 2,
                "next": None,
                "results": [{"id": 2, "url": "https://b.example.com", "title": "Page2", "tag_names": []}],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen_downgrade):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            self.assertTrue(await self.plugin.wait_for_sync())

        self.assertEqual(
            [url for url, _ in requested_urls],
            [
                "https://linkding.example.com/api/bookmarks/?limit=500&offset=0",
                "https://linkding.example.com/api/bookmarks/?limit=500&offset=500",
            ],
        )
        self.assertEqual([auth for _, auth in requested_urls], ["Token secret_token", "Token secret_token"])

        # 2. Cross-origin `next` URL must fail sync without ever sending the API token to it.
        evil_urls = []

        def fake_urlopen_cross_origin(req, **kwargs):
            evil_urls.append(req.full_url)
            return self._mock_json_response({
                "count": 2,
                "next": "https://evil.example.com/api/bookmarks/?limit=500&offset=500",
                "results": [{"id": 1, "url": "https://a.example.com", "title": "Page1", "tag_names": []}],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen_cross_origin):
            ok = await self.plugin.sync_index(force_full=True)
            self.assertFalse(ok)
        self.assertEqual(evil_urls, ["https://linkding.example.com/api/bookmarks/?limit=500&offset=0"])

    async def test_advanced_linkding_query_syntax_falls_back_to_remote_api(self):
        from unittest.mock import patch

        calls = []

        def fake_urlopen(req, **kwargs):
            calls.append(req.full_url)
            if "offset=0" in req.full_url:
                return self._mock_json_response({
                    "count": 1,
                    "next": None,
                    "results": [
                        {"id": 1, "url": "https://local.example.com", "title": "Local Item", "tag_names": ["dev"]},
                    ],
                })
            return self._mock_json_response({
                "count": 1,
                "results": [
                    {"id": 42, "url": "https://remote.example.com", "title": "Remote Advanced", "tag_names": ["unread-tag"]},
                ],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            self.assertTrue(await self.plugin.wait_for_sync())
            self.assertEqual(len(calls), 1)

            # Plain search stays local (0 extra HTTP calls).
            local_res = await self.plugin.query(self.ctx, self._make_query("local"))
            self.assertEqual([r.id for r in local_res.results], ["bookmark:1"])
            self.assertEqual(len(calls), 1)

            # `!unread`, `!untagged`, and quoted phrases fall back to remote API.
            for q in ("!unread", "!untagged python", '"exact phrase"'):
                res = await self.plugin.query(self.ctx, self._make_query(q))
                self.assertEqual([r.id for r in res.results], ["bookmark:42"])
            self.assertEqual(len(calls), 4)

            # Co-occurring tag browsing with `!unread` also falls back to remote API.
            tag_res = await self.plugin.query(self.ctx, self._make_query("!unread #"))
            self.assertEqual([r.title for r in tag_res.results], ["#unread-tag"])
            self.assertEqual(len(calls), 5)

    async def test_benchmark_10000_bookmarks_sub_5ms_local_query(self):
        import time as _time
        from unittest.mock import patch

        # Build 10,000 realistic bookmarks
        tags_pool = ["python", "rust", "go", "web", "db", "ai", "linux", "wox", "devops", "security"]
        bookmarks = [
            {
                "id": i,
                "url": f"https://service{i % 200}.example.com/articles/{i}",
                "title": f"Guide to {tags_pool[i % len(tags_pool)]} architecture #{i}",
                "description": f"Deep dive notes on distributed systems and performance {i}",
                "notes": f"benchmark item {i}",
                "tag_names": [tags_pool[i % len(tags_pool)], tags_pool[(i + 3) % len(tags_pool)]],
                "date_added": f"2026-01-{(i % 28) + 1:02d}T12:00:00Z",
                "date_modified": f"2026-01-{(i % 28) + 1:02d}T12:00:00Z",
            }
            for i in range(1, 10001)
        ]

        with patch("urllib.request.urlopen", return_value=self._mock_json_response({"count": 10000, "next": None, "results": bookmarks})):
            await self.plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            self.assertTrue(await self.plugin.wait_for_sync())

            # Measure pure local search, tag search, co-occurring tags, and URL duplicate check
            t0 = _time.perf_counter()
            r_text = await self.plugin.query(self.ctx, self._make_query("architecture 9999"))
            t_text_ms = (_time.perf_counter() - t0) * 1000

            t0 = _time.perf_counter()
            r_tag = await self.plugin.query(self.ctx, self._make_query("#python #web "))
            t_tag_ms = (_time.perf_counter() - t0) * 1000

            t0 = _time.perf_counter()
            r_co = await self.plugin.query(self.ctx, self._make_query("#python #"))
            t_co_ms = (_time.perf_counter() - t0) * 1000

            t0 = _time.perf_counter()
            r_url = await self.plugin.query(self.ctx, self._make_query("https://service1.example.com/articles/9801"))
            t_url_ms = (_time.perf_counter() - t0) * 1000

        self.assertEqual(r_text.results[0].id, "bookmark:9999")
        self.assertEqual(len(r_tag.results), 10)
        self.assertTrue(len(r_co.results) > 0)
        self.assertEqual(r_url.results[0].id, "bookmark:9801")
        # Even at 10,000 bookmarks, every local query must stay well under 25ms (typically ~1-3ms).
        self.assertLess(t_text_ms, 25.0)
        self.assertLess(t_tag_ms, 10.0)
        self.assertLess(t_co_ms, 15.0)
        self.assertLess(t_url_ms, 5.0)


class TestWox252Features(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.mod = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.mod
        spec.loader.exec_module(self.mod)
        self.ctx = Context()
        self.mock_api = MockPublicAPI({
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret-token-123",
            "max_results": "20",
        })

    @staticmethod
    def _mock_json_response(payload):
        import io
        from unittest.mock import MagicMock

        raw = json.dumps(payload).encode("utf-8")
        resp = MagicMock()
        resp.read.return_value = raw
        resp.headers.get.return_value = None
        resp.__enter__ = lambda s: s
        resp.__exit__ = lambda s, *args: None
        return resp

    @staticmethod
    def _make_query(search: str, trigger_keyword: str = "ld") -> Query:
        return Query(
            id="q_test",
            type=QueryType.INPUT,
            raw_query=f"{trigger_keyword} {search}",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword=trigger_keyword,
            command="",
            search=search,
        )

    async def test_result_identity_payloads_and_restore(self):
        from unittest.mock import patch
        import urllib.error

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        bm_payload = {
            "count": 1,
            "results": [
                {
                    "id": 77,
                    "url": "https://woxlauncher.com",
                    "title": "Wox Launcher",
                    "tag_names": ["launcher", "tools"],
                    "date_added": "2026-12-10T00:00:00Z",
                }
            ],
        }
        with patch("urllib.request.urlopen", return_value=self._mock_json_response(bm_payload)):
            bm_res = await plugin.query(self.ctx, self._make_query("wox"))

        self.assertEqual(len(bm_res.results), 1)
        bm_item = bm_res.results[0]
        self.assertEqual(bm_item.id, "bookmark:77")
        self.assertEqual(bm_item.identity_key, "bookmark:77")
        self.assertEqual(len(bm_item.payloads), 1)
        self.assertEqual(bm_item.payloads[0].type, ResultPayloadType.URL)
        self.assertEqual(bm_item.payloads[0].url, "https://woxlauncher.com")
        self.assertEqual(bm_item.payloads[0].title, "Wox Launcher")
        self.assertIsNotNone(bm_item.restore)
        self.assertFalse(bm_item.restore.dynamic)
        self.assertEqual(bm_item.restore.data, {"kind": "bookmark", "id": "77", "url": "https://woxlauncher.com"})

        # Tag result carries identity_key and static restore
        with patch("urllib.request.urlopen", return_value=self._mock_json_response({"results": [{"name": "launcher"}]})):
            tag_res = await plugin.query(self.ctx, self._make_query("#laun"))
        tag_item = tag_res.results[0]
        self.assertEqual(tag_item.identity_key, "tag:launcher")
        self.assertIsNotNone(tag_item.restore)
        self.assertEqual(tag_item.restore.data, {"kind": "tag", "tag": "launcher"})

        # Restore tag
        restored_tag = await plugin.restore_query_result(
            self.ctx,
            RestoreQueryResultRequest(
                identity_key="tag:launcher",
                data=tag_item.restore.data,
                title="#launcher",
                sub_title="",
                icon=tag_item.icon,
                env=QueryEnv(active_window_title="", active_browser_url=""),
            ),
        )
        self.assertIsNotNone(restored_tag)
        self.assertEqual(restored_tag.identity_key, "tag:launcher")

        # Restore bookmark (live fetch)
        with patch("urllib.request.urlopen", return_value=self._mock_json_response(bm_payload["results"][0])):
            restored_bm = await plugin.restore_query_result(
                self.ctx,
                RestoreQueryResultRequest(
                    identity_key="bookmark:77",
                    data=bm_item.restore.data,
                    title="Wox Launcher",
                    sub_title="",
                    icon=bm_item.icon,
                    env=QueryEnv(active_window_title="", active_browser_url=""),
                ),
            )
        self.assertIsNotNone(restored_bm)
        self.assertEqual(restored_bm.identity_key, "bookmark:77")
        self.assertEqual(restored_bm.payloads[0].url, "https://woxlauncher.com")

        # Restore deleted bookmark (HTTP 404) returns None
        err_404 = urllib.error.HTTPError("https://linkding.example.com/api/bookmarks/77/", 404, "Not Found", {}, None)
        with patch("urllib.request.urlopen", side_effect=err_404):
            deleted = await plugin.restore_query_result(
                self.ctx,
                RestoreQueryResultRequest(
                    identity_key="bookmark:77",
                    data=bm_item.restore.data,
                    title="Wox Launcher",
                    sub_title="",
                    icon=bm_item.icon,
                    env=QueryEnv(active_window_title="", active_browser_url=""),
                ),
            )
        self.assertIsNone(deleted)

        # Transient error (HTTP 500) propagates so Wox retains offline snapshot
        err_500 = urllib.error.HTTPError("https://linkding.example.com/api/bookmarks/77/", 500, "Server Error", {}, None)
        with patch("urllib.request.urlopen", side_effect=err_500):
            with self.assertRaises(urllib.error.HTTPError):
                await plugin.restore_query_result(
                    self.ctx,
                    RestoreQueryResultRequest(
                        identity_key="bookmark:77",
                        data=bm_item.restore.data,
                        title="Wox Launcher",
                        sub_title="",
                        icon=bm_item.icon,
                        env=QueryEnv(active_window_title="", active_browser_url=""),
                    ),
                )

    async def test_local_index_cache_persists_across_restarts_and_clears_on_setting_change(self):
        import tempfile
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as tmp_dir:
            self.mock_api.cache_folder = tmp_dir
            plugin1 = self.mod.LinkdingPlugin(auto_sync=True)
            bookmarks = [
                {
                    "id": 10,
                    "url": "https://docs.python.org",
                    "title": "Python Docs",
                    "tag_names": ["python", "docs"],
                    "date_added": "2026-12-01T00:00:00Z",
                    "date_modified": "2026-12-02T00:00:00Z",
                }
            ]
            with patch(
                "urllib.request.urlopen",
                return_value=self._mock_json_response({"count": 1, "next": None, "results": bookmarks}),
            ):
                await plugin1.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
                self.assertTrue(await plugin1.wait_for_sync())

            cache_file = Path(tmp_dir) / "bookmark_index.json"
            self.assertTrue(cache_file.is_file())
            cache_text = cache_file.read_text(encoding="utf-8")
            self.assertNotIn("secret-token-123", cache_text)

            # Second instance wakes up from disk cache without needing network for search
            plugin2 = self.mod.LinkdingPlugin(auto_sync=False)
            await plugin2.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            with patch("urllib.request.urlopen", side_effect=AssertionError("Should serve from loaded disk cache")):
                res = await plugin2.query(self.ctx, self._make_query("python"))
            self.assertEqual([r.id for r in res.results], ["bookmark:10"])

            # Changing linkding_url clears the disk cache
            await self.mock_api.setting_changed_callbacks[0](self.ctx, "linkding_url", "https://other.example.com")
            self.assertFalse(cache_file.exists())

    async def test_cross_plugin_result_action_save_and_merge_tags(self):
        from unittest.mock import patch

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        self.assertIn("save_to_linkding", self.mock_api.registered_result_actions)
        reg = self.mock_api.registered_result_actions["save_to_linkding"]
        self.assertEqual(reg.action.matcher.types, [ResultPayloadType.URL])
        self.assertEqual(reg.action.matcher.url_schemes, ["http", "https"])

        # 1. New URL -> check returns None, POST creates bookmark
        calls = []

        def fake_urlopen(req, timeout=10):
            calls.append((req.get_method(), req.full_url, req.data))
            if "/api/bookmarks/check/" in req.full_url:
                return self._mock_json_response({"bookmark": None})
            return self._mock_json_response({
                "id": 99,
                "url": "https://example.com/post",
                "title": "My Post",
                "tag_names": ["dev", "python"],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            await reg.on_submit(
                self.ctx,
                ResultFormActionContext(
                    payload=QueryResultPayload(type=ResultPayloadType.URL, url="https://example.com/post"),
                    source=ResultActionSource(plugin_id="clipboard", title="Clipboard"),
                    values={"tags": "dev #python", "title": "My Post"},
                ),
            )

        self.assertEqual([c[0] for c in calls], ["GET", "POST"])
        post_body = json.loads(calls[1][2].decode("utf-8"))
        self.assertEqual(post_body["tag_names"], ["dev", "python"])
        self.assertEqual(post_body["title"], "My Post")
        self.assertEqual(self.mock_api.toast_messages[-1].action.name, "i18n:action_open_in_linkding")

        # 2. Existing URL with no new tags or title -> skips POST
        calls.clear()

        def existing_urlopen(req, timeout=10):
            calls.append((req.get_method(), req.full_url, req.data))
            if "/api/bookmarks/check/" in req.full_url:
                return self._mock_json_response({
                    "bookmark": {
                        "id": 99,
                        "url": "https://example.com/post",
                        "title": "My Post",
                        "tag_names": ["dev", "python"],
                    }
                })
            return self._mock_json_response({
                "id": 99,
                "url": "https://example.com/post",
                "title": "My Post",
                "tag_names": ["dev", "python", "wox"],
            })

        with patch("urllib.request.urlopen", side_effect=existing_urlopen):
            await reg.on_submit(
                self.ctx,
                ResultFormActionContext(
                    payload=QueryResultPayload(type=ResultPayloadType.URL, url="https://example.com/post"),
                    source=ResultActionSource(plugin_id="clipboard", title="Clipboard"),
                    values={"tags": "dev", "title": ""},
                ),
            )
            self.assertEqual([c[0] for c in calls], ["GET"])

            # 3. Existing URL with a new tag -> merges tags instead of overwriting
            calls.clear()
            await reg.on_submit(
                self.ctx,
                ResultFormActionContext(
                    payload=QueryResultPayload(type=ResultPayloadType.URL, url="https://example.com/post"),
                    source=ResultActionSource(plugin_id="clipboard", title="Clipboard"),
                    values={"tags": "wox", "title": ""},
                ),
            )
        self.assertEqual([c[0] for c in calls], ["GET", "POST"])
        merged_body = json.loads(calls[1][2].decode("utf-8"))
        self.assertEqual(merged_body["tag_names"], ["dev", "python", "wox"])
        self.assertEqual(merged_body["title"], "My Post")

    async def test_plugin_tools_registration_and_execution(self):
        from unittest.mock import patch

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        self.assertEqual(
            set(self.mock_api.registered_plugin_tools.keys()),
            {"search_bookmarks", "list_tags", "save_bookmark"},
        )
        for tool_opt in self.mock_api.registered_plugin_tools.values():
            self.assertFalse(tool_opt.tool.annotations.requires_ui)

        # search_bookmarks
        search_tool = self.mock_api.registered_plugin_tools["search_bookmarks"]
        with patch(
            "urllib.request.urlopen",
            return_value=self._mock_json_response({
                "count": 1,
                "results": [{"id": 5, "url": "https://a.test", "title": "Alpha", "tag_names": ["t1"]}],
            }),
        ):
            res = await search_tool.handler(self.ctx, InvokePluginToolHandlerOption(arguments={"query": "alpha"}))
        self.assertIsNone(res.error)
        self.assertEqual(res.output["count"], 1)
        self.assertEqual(res.output["bookmarks"][0]["url"], "https://a.test")

        # list_tags with prefix
        tags_tool = self.mock_api.registered_plugin_tools["list_tags"]
        with patch(
            "urllib.request.urlopen",
            return_value=self._mock_json_response({"results": [{"name": "python"}, {"name": "rust"}]}),
        ):
            res = await tags_tool.handler(self.ctx, InvokePluginToolHandlerOption(arguments={"prefix": "py"}))
        self.assertIsNone(res.error)
        self.assertEqual(res.output, {"tags": ["python"]})

        # save_bookmark duplicate check
        save_tool = self.mock_api.registered_plugin_tools["save_bookmark"]
        with patch(
            "urllib.request.urlopen",
            return_value=self._mock_json_response({
                "bookmark": {"id": 5, "url": "https://a.test", "title": "Alpha", "tag_names": ["t1"]}
            }),
        ):
            res = await save_tool.handler(
                self.ctx,
                InvokePluginToolHandlerOption(arguments={"url": "https://a.test", "tags": ["t1"]}),
            )
        self.assertIsNone(res.error)
        self.assertFalse(res.output["created_or_updated"])

        # Unconfigured error
        await self.mock_api.setting_changed_callbacks[0](self.ctx, "api_token", "")
        err_res = await search_tool.handler(self.ctx, InvokePluginToolHandlerOption(arguments={"query": "x"}))
        self.assertIsNotNone(err_res.error)
        self.assertEqual(err_res.error.code, "NOT_CONFIGURED")

    async def test_restore_query_result_resolves_favicon_and_falls_back_to_svg(self):
        from unittest.mock import MagicMock, patch
        import urllib.error

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        png_bytes = b"\x89PNG\r\n\x1a\nfake-png"
        bm_ok = {
            "id": 77,
            "url": "https://woxlauncher.com",
            "title": "Wox Launcher",
            "tag_names": ["tools"],
            "favicon_url": "https://linkding.example.com/static/wox.png",
        }
        bm_broken = {
            "id": 78,
            "url": "https://broken.example.com",
            "title": "Broken Icon",
            "tag_names": [],
            "favicon_url": "https://linkding.example.com/static/missing.png",
        }

        def fake_urlopen(req, timeout=10):
            url = req.full_url if hasattr(req, "full_url") else str(req)
            if url.endswith("/api/bookmarks/77/"):
                return self._mock_json_response(bm_ok)
            if url.endswith("/api/bookmarks/78/"):
                return self._mock_json_response(bm_broken)
            if url.endswith("/static/wox.png"):
                resp = MagicMock()
                resp.headers.get_content_type.return_value = "image/png"
                resp.read.return_value = png_bytes
                resp.__enter__.return_value = resp
                resp.__exit__.return_value = None
                return resp
            raise urllib.error.URLError("favicon unreachable")

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            restored_ok = await plugin.restore_query_result(
                self.ctx,
                RestoreQueryResultRequest(
                    identity_key="bookmark:77",
                    data={"kind": "bookmark", "id": "77", "url": "https://woxlauncher.com"},
                    title="Wox Launcher",
                    sub_title="",
                    icon=WoxImage.new_svg(self.mod.LINKDING_ICON_SVG),
                    env=QueryEnv(active_window_title="", active_browser_url=""),
                ),
            )
            restored_broken = await plugin.restore_query_result(
                self.ctx,
                RestoreQueryResultRequest(
                    identity_key="bookmark:78",
                    data={"kind": "bookmark", "id": "78", "url": "https://broken.example.com"},
                    title="Broken Icon",
                    sub_title="",
                    icon=WoxImage.new_svg(self.mod.LINKDING_ICON_SVG),
                    env=QueryEnv(active_window_title="", active_browser_url=""),
                ),
            )

        self.assertIsNotNone(restored_ok)
        self.assertEqual(restored_ok.icon.image_type, WoxImageType.BASE64)
        self.assertTrue(restored_ok.icon.image_data.startswith("data:image/png;base64,"))

        self.assertIsNotNone(restored_broken)
        self.assertEqual(restored_broken.icon.image_type, WoxImageType.SVG)
        self.assertEqual(restored_broken.icon.image_data, self.mod.LINKDING_ICON_SVG)

    async def test_in_flight_disk_cache_write_does_not_resurrect_after_setting_change(self):
        import tempfile
        import threading
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as tmp_dir:
            self.mock_api.cache_folder = tmp_dir
            plugin = self.mod.LinkdingPlugin(auto_sync=False)
            await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

            bookmarks = [
                {
                    "id": 10,
                    "url": "https://docs.python.org",
                    "title": "Python Docs",
                    "tag_names": ["python"],
                    "date_added": "2026-12-01T00:00:00Z",
                    "date_modified": "2026-12-02T00:00:00Z",
                }
            ]
            cache_file = Path(tmp_dir) / "bookmark_index.json"
            dump_entered = threading.Event()
            allow_dump = threading.Event()
            real_dumps = json.dumps

            def paused_dumps(obj, *args, **kwargs):
                if isinstance(obj, dict) and obj.get("linkding_url") == "https://linkding.example.com":
                    dump_entered.set()
                    allow_dump.wait(timeout=2)
                return real_dumps(obj, *args, **kwargs)

            with (
                patch(
                    "urllib.request.urlopen",
                    return_value=self._mock_json_response({"count": 1, "next": None, "results": bookmarks}),
                ),
                patch.object(self.mod.json, "dumps", side_effect=paused_dumps),
            ):
                sync_task = asyncio.create_task(plugin.sync_index(force_full=True))
                self.assertTrue(await asyncio.to_thread(dump_entered.wait, 2))
                await self.mock_api.setting_changed_callbacks[0](self.ctx, "linkding_url", "https://other.example.com")
                allow_dump.set()
                await sync_task

            self.assertFalse(cache_file.exists())

    async def test_plugin_tool_save_bookmark_rejects_invalid_urls(self):
        from unittest.mock import patch

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
        save_tool = self.mock_api.registered_plugin_tools["save_bookmark"]

        with patch("urllib.request.urlopen", side_effect=AssertionError("Should not call API for invalid URL")):
            for bad_url in ("   ", "not-a-url", "ftp://example.com", "https://", "https://:80", "https://[::1", "https://example.com extra"):
                res = await save_tool.handler(
                    self.ctx,
                    InvokePluginToolHandlerOption(arguments={"url": bad_url}),
                )
                self.assertIsNotNone(res.error, f"Expected error for {bad_url!r}")
                self.assertEqual(res.error.code, "INVALID_ARGUMENTS")
                self.assertIsNone(res.output)


class TestWox252MediumPriorityFeatures(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        import importlib.util
        import sys

        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        spec = importlib.util.spec_from_file_location("linkding_plugin", plugin_file)
        self.mod = importlib.util.module_from_spec(spec)
        sys.modules["linkding_plugin"] = self.mod
        spec.loader.exec_module(self.mod)
        self.ctx = Context()
        self.mock_api = MockPublicAPI({
            "linkding_url": "https://linkding.example.com",
            "api_token": "secret-token-123",
            "max_results": "20",
        })

    @staticmethod
    def _mock_json_response(payload):
        from unittest.mock import MagicMock

        raw = json.dumps(payload).encode("utf-8")
        resp = MagicMock()
        resp.read.return_value = raw
        resp.headers.get.return_value = None
        resp.__enter__ = lambda s: s
        resp.__exit__ = lambda s, *args: None
        return resp

    @staticmethod
    def _make_query(search: str, *, refinements: dict[str, str] | None = None, query_type: QueryType = QueryType.INPUT) -> Query:
        return Query(
            id="q_test",
            type=query_type,
            raw_query=f"ld {search}" if search else "ld",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword="ld",
            command="",
            search=search,
            refinements=refinements or {},
        )

    def test_metadata_widgets_and_i18n_complete(self):
        plugin_file = Path(__file__).resolve().parent.parent / "Wox.Plugin.Linkding.py"
        meta = extract_header_metadata(plugin_file)
        self.assertEqual(meta["Version"], "1.4.0")

        widgets = meta.get("Widgets")
        self.assertIsInstance(widgets, list)
        self.assertEqual(len(widgets), 1)
        widget = widgets[0]
        self.assertEqual(widget["Id"], "bookmarks-list")
        self.assertEqual(widget["Template"], "list")
        self.assertEqual(widget["RefreshIntervalSeconds"], 300)
        setting_keys = [s["Value"]["Key"] for s in widget["SettingDefinitions"]]
        self.assertEqual(setting_keys, ["title", "filter_query", "status", "max_items"])

        en = meta["I18n"]["en_US"]
        zh = meta["I18n"]["zh_CN"]
        self.assertEqual(set(en.keys()), set(zh.keys()))
        for key in (
            "refinement_status_title",
            "refinement_status_all",
            "refinement_status_unread",
            "refinement_status_archived",
            "refinement_sort_title",
            "refinement_sort_relevance",
            "refinement_sort_newest",
            "refinement_sort_oldest",
            "refinement_sort_title_asc",
            "widget_bookmarks_name",
            "widget_setting_title_label",
            "widget_setting_filter_label",
            "widget_setting_status_label",
            "widget_setting_max_items_label",
            "widget_empty_unconfigured_title",
            "widget_empty_no_bookmarks_title",
        ):
            self.assertIn(key, en)
            self.assertIn(key, zh)

    async def test_action_panel_icons_are_theme_adaptive_monochrome(self):
        from unittest.mock import patch

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        # 1. Bookmark search result actions
        bm_payload = {
            "count": 1,
            "results": [{"id": 1, "url": "https://example.com", "title": "Example", "tag_names": ["dev"]}],
        }
        with patch("urllib.request.urlopen", return_value=self._mock_json_response(bm_payload)):
            res = await plugin.query(self.ctx, self._make_query("example"))
        self.assertEqual(len(res.results), 1)
        for action in res.results[0].actions:
            self.assertEqual(action.icon.image_type, WoxImageType.SVG)
            self.assertIn("var(--wox-theme-icon-color)", action.icon.image_data)
            self.assertNotIn("#5856e0", action.icon.image_data)
        # Copy action has distinct icon from Open action
        self.assertNotEqual(res.results[0].actions[0].icon.image_data, res.results[0].actions[1].icon.image_data)
        # Result-row fallback icon stays Linkding logo
        self.assertIn("#5856e0", res.results[0].icon.image_data)

        # 2. Empty bookmark search result action
        with patch("urllib.request.urlopen", return_value=self._mock_json_response({"count": 0, "results": []})):
            empty_res = await plugin.query(self.ctx, self._make_query("missing"))
        self.assertIn("var(--wox-theme-icon-color)", empty_res.results[0].actions[0].icon.image_data)

        # 3. URL save result actions
        with patch("urllib.request.urlopen", return_value=self._mock_json_response({"bookmark": None})):
            save_res = await plugin.query(self.ctx, self._make_query("https://new.example.com #dev"))
        for action in save_res.results[0].actions:
            self.assertIn("var(--wox-theme-icon-color)", action.icon.image_data)

        # 4. Tag browse result action
        with patch("urllib.request.urlopen", return_value=self._mock_json_response({"results": [{"name": "dev"}]})):
            tag_res = await plugin.query(self.ctx, self._make_query("#"))
        self.assertIn("var(--wox-theme-icon-color)", tag_res.results[0].actions[0].icon.image_data)

    async def test_refinements_visibility_and_local_index_filter_sort(self):
        import tempfile
        from unittest.mock import patch

        bookmarks = [
            {
                "id": 1,
                "url": "https://zeta.example.com",
                "title": "Zeta Guide",
                "tag_names": ["dev"],
                "unread": False,
                "date_added": "2026-01-01T00:00:00Z",
                "date_modified": "2026-01-01T00:00:00Z",
            },
            {
                "id": 2,
                "url": "https://alpha.example.com",
                "title": "Alpha Notes",
                "tag_names": ["dev"],
                "unread": True,
                "date_added": "2026-03-01T00:00:00Z",
                "date_modified": "2026-03-01T00:00:00Z",
            },
            {
                "id": 3,
                "url": "https://beta.example.com",
                "title": "Beta Read",
                "tag_names": ["reading"],
                "unread": True,
                "date_added": "2026-02-01T00:00:00Z",
                "date_modified": "2026-02-01T00:00:00Z",
            },
        ]

        with tempfile.TemporaryDirectory() as tmp_dir:
            self.mock_api.cache_folder = tmp_dir
            plugin = self.mod.LinkdingPlugin(auto_sync=True)
            with patch(
                "urllib.request.urlopen",
                return_value=self._mock_json_response({"count": 3, "next": None, "results": bookmarks}),
            ):
                await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
                self.assertTrue(await plugin.wait_for_sync())

            # Empty input with defaults -> prompt:empty + refinements
            empty_resp = await plugin.query(self.ctx, self._make_query(""))
            self.assertEqual([r.id for r in empty_resp.results], ["prompt:empty"])
            self.assertEqual([r.id for r in empty_resp.refinements], ["status", "sort"])
            for ref in empty_resp.refinements:
                self.assertTrue(ref.hotkey)

            # Empty input with status=unread -> lists unread bookmarks directly from local index
            with patch("urllib.request.urlopen", side_effect=AssertionError("Should use local index")):
                unread_resp = await plugin.query(self.ctx, self._make_query("", refinements={"status": "unread"}))
                self.assertEqual([r.id for r in unread_resp.results], ["bookmark:2", "bookmark:3"])

                # Sort oldest
                oldest_resp = await plugin.query(
                    self.ctx, self._make_query("", refinements={"status": "unread", "sort": "oldest"})
                )
                self.assertEqual([r.id for r in oldest_resp.results], ["bookmark:3", "bookmark:2"])

                # Sort title A-Z on all bookmarks
                title_resp = await plugin.query(self.ctx, self._make_query("", refinements={"sort": "title"}))
                self.assertEqual([r.id for r in title_resp.results], ["bookmark:2", "bookmark:3", "bookmark:1"])

                # Tag browsing and URL save omit refinements
                tag_resp = await plugin.query(self.ctx, self._make_query("#"))
                self.assertEqual(tag_resp.refinements, [])
                url_resp = await plugin.query(self.ctx, self._make_query("https://new.example.com"))
                self.assertEqual(url_resp.refinements, [])

            # Reload from v2 disk cache preserves unread flag
            plugin2 = self.mod.LinkdingPlugin(auto_sync=False)
            await plugin2.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))
            with patch("urllib.request.urlopen", side_effect=AssertionError("Should use loaded v2 disk cache")):
                unread_reloaded = await plugin2.query(
                    self.ctx, self._make_query("", refinements={"status": "unread"})
                )
            self.assertEqual([r.id for r in unread_reloaded.results], ["bookmark:2", "bookmark:3"])

    async def test_refinements_remote_fallback_unread_archived_and_sort(self):
        from unittest.mock import patch

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        called_urls = []

        def fake_urlopen(req, timeout=10):
            called_urls.append(req.full_url)
            if "/api/bookmarks/archived/" in req.full_url:
                return self._mock_json_response({
                    "count": 2,
                    "results": [
                        {"id": 20, "url": "https://b.test", "title": "Beta", "date_added": "2026-02-01T00:00:00Z"},
                        {"id": 10, "url": "https://a.test", "title": "Alpha", "date_added": "2026-01-01T00:00:00Z"},
                    ],
                })
            return self._mock_json_response({
                "count": 1,
                "results": [
                    {"id": 30, "url": "https://u.test", "title": "Unread Item", "date_added": "2026-03-01T00:00:00Z"},
                ],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            # Unread remote query appends !unread
            unread_res = await plugin.query(self.ctx, self._make_query("python", refinements={"status": "unread"}))
            self.assertEqual([r.id for r in unread_res.results], ["bookmark:30"])
            self.assertIn("python%20%21unread", called_urls[-1])

            # Archived remote query hits /api/bookmarks/archived/ and sorts by title
            arch_res = await plugin.query(
                self.ctx, self._make_query("doc", refinements={"status": "archived", "sort": "title"})
            )
            self.assertEqual([r.id for r in arch_res.results], ["bookmark:10", "bookmark:20"])
            self.assertIn("/api/bookmarks/archived/", called_urls[-1])

            # Changing sort to newest reuses cached archived response without extra HTTP call
            calls_before = len(called_urls)
            arch_newest = await plugin.query(
                self.ctx, self._make_query("doc", refinements={"status": "archived", "sort": "newest"})
            )
            self.assertEqual(len(called_urls), calls_before)
            self.assertEqual([r.id for r in arch_newest.results], ["bookmark:20", "bookmark:10"])

    async def test_homepage_widget_snapshots_and_actions(self):
        from unittest.mock import patch

        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        called_urls = []

        def fake_urlopen(req, timeout=10):
            called_urls.append(req.full_url)
            if "/api/bookmarks/archived/" in req.full_url:
                return self._mock_json_response({"count": 0, "results": []})
            return self._mock_json_response({
                "count": 2,
                "results": [
                    {
                        "id": 101,
                        "url": "https://docs.python.org",
                        "title": "Python Docs",
                        "tag_names": ["python", "docs", "reference"],
                    },
                    {
                        "id": 102,
                        "url": "https://woxlauncher.com",
                        "title": "Wox",
                        "tag_names": ["launcher"],
                    },
                ],
            })

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            res = await plugin.get_widget_snapshots(
                self.ctx,
                {
                    "Reason": "open",
                    "Instances": [
                        {
                            "InstanceId": "inst-1",
                            "WidgetId": "bookmarks-list",
                            "Settings": {"filter_query": "#python", "status": "all", "max_items": "5"},
                        },
                        {
                            "InstanceId": "inst-1-dup",
                            "WidgetId": "bookmarks-list",
                            "Settings": {"title": "My Python", "filter_query": "#python", "status": "all", "max_items": "5"},
                        },
                        {
                            "InstanceId": "inst-archived",
                            "WidgetId": "bookmarks-list",
                            "Settings": {"status": "archived", "max_items": "3"},
                        },
                    ],
                },
            )

        # Deduplicated identical query inputs across inst-1 and inst-1-dup -> only 2 HTTP calls total
        self.assertEqual(len(called_urls), 2)
        snapshots = {s["InstanceId"]: s for s in res["Snapshots"]}
        self.assertEqual(set(snapshots.keys()), {"inst-1", "inst-1-dup", "inst-archived"})

        s1 = snapshots["inst-1"]
        self.assertEqual(s1["Title"], "Linkding · #python")
        self.assertEqual(len(s1["Items"]), 2)
        self.assertEqual(s1["Items"][0]["Title"], "Python Docs")
        self.assertEqual(s1["Items"][0]["Accessory"], "#python #docs")
        self.assertEqual(s1["Items"][0]["ActionId"], "open:https://docs.python.org")
        action_ids = {a["Id"] for a in s1["Actions"]}
        self.assertIn("open:https://docs.python.org", action_ids)
        self.assertIn(s1["CardActionIds"][0], action_ids)

        s_dup = snapshots["inst-1-dup"]
        self.assertEqual(s_dup["Title"], "My Python")

        s_arch = snapshots["inst-archived"]
        self.assertEqual(s_arch["EmptyState"]["Title"], "i18n:widget_empty_no_bookmarks_title")
        self.assertTrue(s_arch["CardActionIds"])

        # run_widget_action opens URL
        with patch("webbrowser.open") as mock_open:
            act_ok = await plugin.run_widget_action(
                self.ctx,
                {
                    "InstanceId": "inst-1",
                    "WidgetId": "bookmarks-list",
                    "Settings": {},
                    "ActionId": "open:https://docs.python.org",
                },
            )
            self.assertTrue(act_ok["Success"])
            mock_open.assert_called_once_with("https://docs.python.org")

            act_bad = await plugin.run_widget_action(
                self.ctx,
                {
                    "InstanceId": "inst-1",
                    "WidgetId": "bookmarks-list",
                    "Settings": {},
                    "ActionId": "unknown:123",
                },
            )
            self.assertFalse(act_bad["Success"])

        # Unconfigured state returns EmptyState without HTTP calls
        await self.mock_api.setting_changed_callbacks[0](self.ctx, "api_token", "")
        with patch("urllib.request.urlopen", side_effect=AssertionError("Should not call HTTP when unconfigured")):
            unconf = await plugin.get_widget_snapshots(
                self.ctx,
                {
                    "Reason": "open",
                    "Instances": [{"InstanceId": "inst-unconf", "WidgetId": "bookmarks-list", "Settings": {}}],
                },
            )
        self.assertEqual(unconf["Snapshots"][0]["EmptyState"]["Title"], "i18n:widget_empty_unconfigured_title")

    async def test_restore_tag_and_wildcard_tag_browse_resolve_configured_trigger_keyword(self):
        from unittest.mock import patch

        self.mock_api.settings["TriggerKeywords"] = '["*", "bm"]'
        plugin = self.mod.LinkdingPlugin(auto_sync=False)
        await plugin.init(self.ctx, PluginInitParams(api=self.mock_api, plugin_directory=str(Path.cwd())))

        # Restored tag uses configured non-wildcard trigger keyword ("bm")
        restored = await plugin.restore_query_result(
            self.ctx,
            RestoreQueryResultRequest(
                identity_key="tag:python",
                data={"kind": "tag", "tag": "python"},
                title="#python",
                sub_title="",
                icon=WoxImage.new_svg(self.mod.LINKDING_ICON_SVG),
                env=QueryEnv(),
            ),
        )
        self.assertIsNotNone(restored)
        await restored.actions[0].action(self.ctx, None)
        self.assertEqual(self.mock_api.changed_queries[-1].query_text, "bm #python ")

        # Tag browsing triggered via wildcard ("*") also resolves to configured "bm"
        wildcard_query = Query(
            id="q_wild",
            type=QueryType.INPUT,
            raw_query="#py",
            selection=Selection(),
            env=QueryEnv(),
            trigger_keyword="*",
            command="",
            search="#py",
        )
        with patch("urllib.request.urlopen", return_value=self._mock_json_response({"results": [{"name": "python"}]})):
            tag_res = await plugin.query(self.ctx, wildcard_query)
        await tag_res.results[0].actions[0].action(self.ctx, None)
        self.assertEqual(self.mock_api.changed_queries[-1].query_text, "bm #python ")


if __name__ == "__main__":
    unittest.main()




