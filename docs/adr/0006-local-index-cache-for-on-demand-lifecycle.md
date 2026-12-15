# Persist Local Index Cache in Wox Cache Folder for On-Demand Lifecycle

We decided to persist the **Bookmark Store**'s synchronized **Bookmark** snapshot and `modified_since` watermark as a single JSON file inside Wox's plugin cache directory (`get_cache_folder`), while keeping favicons memory-only and never writing credentials (`api_token`) to disk. Starting in Wox 2.5.2, Python plugins run on demand and stop when idle; without a machine-local snapshot, every wake-up would lose the in-memory index and trigger a cold full sync. Storing the snapshot in `get_cache_folder` keeps rebuildable data out of Wox's cloud-synced settings store, isolates it by Linkding instance URL, and lets Wox clean it up automatically on uninstall.

## Considered Options

- **Keep the index strictly in memory**: Simplest implementation, but Wox 2.5.2 idle shutdown wipes the index and forces slow remote fallbacks and full re-syncs on every wake-up.
- **Store the snapshot via the Wox Settings API (`set_setting`)**: Rejected because plugin settings are cloud-synced across devices; writing index snapshots would bloat sync history and replicate machine-local rebuildable cache.
- **Cache both the bookmark index and downloaded favicons on disk**: Rejected under KISS; managing per-URL favicon files, eviction, and corruption recovery adds unnecessary disk complexity for low-impact visual icons.
- **Persist a single JSON index snapshot under `get_cache_folder` (chosen)**: Enables sub-second cold-start search with incremental `modified_since` refresh, stays strictly local and rebuildable, and gracefully degrades to in-memory operation if the cache path is unavailable.
