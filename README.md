# Wox.Plugin.Linkding

<p align="center">
  <img src="https://raw.githubusercontent.com/sissbruecker/linkding/master/assets/logo.png" width="128" height="128" alt="Linkding Logo" />
</p>

<p align="center">
  <strong>A <a href="https://github.com/Wox-launcher/Wox">Wox</a> launcher plugin for searching, saving, and managing bookmarks from a self-hosted <a href="https://github.com/sissbruecker/linkding">Linkding</a> service.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Wox-v2.5.2+-5856e0.svg" alt="Min Wox Version" />
  <img src="https://img.shields.io/badge/Runtime-Python%203-blue.svg" alt="Python Runtime" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License" />
</p>

<p align="center">
  English | <a href="README_zh.md">简体中文</a>
</p>

---

## 📖 Introduction

**Wox.Plugin.Linkding** is a single-file Python SDK plugin that allows you to quickly search, smartly save, and navigate tags in your self-hosted Linkding bookmark service directly through Wox.

---

## ✨ Features

- 🔍 **Instant Bookmark Search**
  - Powered by a background-synced local bookmark index, typing `ld <keyword>` searches across bookmark titles, descriptions, notes, and URLs in sub-milliseconds.
  - Supports advanced Linkding query syntax (e.g., `!unread`, `!untagged`, `"exact phrase"`) by automatically delegating those queries to the remote Linkding API.
- 🏷️ **Tag Browsing & Co-occurring Tag Filtering**
  - Type `ld #` to list all tags; type `ld #<prefix>` (e.g., `ld #dev`) for real-time, case-insensitive prefix filtering.
  - Supports multi-tag co-occurring filtering (e.g., `ld #dev #`), scoping candidates to tags present in the current matching subset with occurrence counts to avoid zero-result combinations.
- ➕ **Smart Bookmark Creation**
  - Type or paste a URL directly (e.g., `ld https://...` or `ld woxlauncher.com`) to check for duplicates and switch to bookmark creation mode.
  - Quick tag assignment: `ld woxlauncher.com #tech #dev` automatically extracts space-separated `#tag`s and applies them to the bookmark.
  - Custom title support: non-tag words after an explicit-scheme URL are saved as the bookmark title (e.g., `ld https://example.com My Title #dev`).
- 📌 **Selection Query Support**
  - Select text or a URL and press the Wox Selection hotkey to interact with Linkding: recognized URLs trigger duplicate checking and quick saving, while plain text shows a bookmark preview list that expands into an interactive search on Enter.
- 🎛️ **Query Refinements & Homepage Widget**
  - Filter bookmark searches by **Status** (`All`, `Unread`, `Archived`) and **Sort** order (`Default`, `Newest`, `Oldest`, `Title A-Z`) directly from Wox query refinements.
  - Add the **Linkding Bookmarks** widget to your Wox homepage with customizable card title, filter query, status, and item limit.
- 🔗 **Cross-Plugin Actions & AI Plugin Tools**
  - Save URL results from any other Wox plugin directly via the **Save to Linkding** result action with optional title and tags.
  - Exposes `search_bookmarks`, `list_tags`, and `save_bookmark` tools for Wox AI workflows, backed by persistent disk cache for instant cold starts.

---

## 🛠️ Installation & Configuration

### 1. Obtain Linkding API Token

1. Log in to your Linkding web interface.
2. Navigate to **Settings** -> locate the **REST API** section.
3. Copy the generated **API Token**.

### 2. Configure Plugin in Wox

1. Open Wox, type `ld`, or open Wox Settings and find the **Linkding** plugin.
2. Configure the following fields:
   - **Linkding URL**: Base URL of your Linkding instance (e.g., `https://linkding.example.com`, without trailing slash).
   - **API Token**: The REST API Token copied in the previous step.
   - **Max Results**: Maximum number of search results to display (default: `20`).

---

## 💡 Usage Guide

| Scenario | Example Input | Description |
| :--- | :--- | :--- |
| **Basic Search** | `ld python` | Search bookmarks containing "python", displaying title, URL, and associated tags |
| **Browse All Tags** | `ld #` | List all available tags |
| **Filter Tags by Prefix** | `ld #dev` | Filter tags starting with "dev"; select a tag and press Enter to autocomplete |
| **Co-occurring Tags** | `ld #dev #` | Show only tags that co-occur with `#dev` bookmarks along with match counts |
| **Tag + Keyword Search** | `ld #dev fastapi` | Search for bookmarks tagged `dev` that also match "fastapi" |
| **Advanced Query Syntax** | `ld !unread` / `ld "exact phrase"` | Delegate Linkding filter and exact-phrase syntax directly to the server |
| **Quick Add Bookmark** | `ld https://news.ycombinator.com` | Check if URL exists, press Enter to quickly save |
| **Add Bookmark with Tags** | `ld https://github.com #dev #git` | Save bookmark and automatically attach `dev` and `git` tags |
| **Add with Custom Title** | `ld https://github.com GitHub Home #dev` | Save bookmark with a custom title and attached tags |

---

## 🧑‍💻 Development & Testing

This project uses standard Python `unittest` and `mypy` for quality assurance.

### Set Up the Development Environment

Wox supplies `wox_plugin` when running the plugin. For local imports, editor completion, and tests, install the SDK and type checker in a virtual environment (Python 3.12 recommended):

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\Activate.ps1
```

On macOS/Linux, use `.venv/bin/python` and `source .venv/bin/activate` instead. In VS Code, select the project's `.venv` through **Python: Select Interpreter** if an interpreter was already selected. Reload the editor window if the missing-import diagnostic persists.

### Run Full Test Suite

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

### Run Type Checking

```bash
python -m mypy Wox.Plugin.Linkding.py tests/test_plugin.py
```

---

## 🙏 Acknowledgements

- [Linkding](https://github.com/sissbruecker/linkding) is created by [Sascha Ißbrücker](https://github.com/sissbruecker) and licensed under the MIT License.
- Built for the [Wox](https://github.com/Wox-launcher/Wox) launcher ecosystem.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
