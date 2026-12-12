# MetaMerge Plugins 🔌

Official plugin registry and starter plugins for **[MetaMerge](https://github.com/mahorobalab/meta-merge)**.

This repository serves two roles (inspired by SchemaStore & Obsidian Community Plugins):
1. **Official Plugin Registry (`registry.json`)**: A PR-reviewed catalog of verified community and official plugins with zero hosting cost.
2. **Official Starter Plugins (`plugins/`)**: Ready-to-use cross-platform examples showing how to author `unpack`, `prediff`, and `script` plugins.

---

## 📦 Repository Structure

```text
meta-merge-plugins/
├── registry.json              # Verified plugin catalog (submit via Pull Request)
├── plugins/
│   ├── log-normalizer/        # Prediff: masks ISO-8601 timestamps & UUIDs
│   └── json-sort-keys/        # Prediff: recursively sorts JSON keys
├── CONTRIBUTING.md            # How to create & submit a plugin PR
└── LICENSE                    # MIT License
```

## 🛠️ Two Ways to Author a MetaMerge Plugin

### 1. Manifest Plugin (`plugin.json` — Recommended)
Place a `plugin.json` inside a subfolder of your MetaMerge plugins directory (or at the root of your own GitHub repository):

```json
{
  "name": "Log Normalizer",
  "kind": "prediff",
  "version": "0.1.0",
  "description": "Masks timestamps and UUIDs before comparison.",
  "extensions": [".log", ".txt"],
  "command": "python",
  "args": ["prediff_log.py", "{file}"]
}
```

- `kind`: `"unpack"` | `"prediff"` | `"script"`
- `{file}` in `args` is replaced with the target file path.
- Input can also be read from `stdin`; transformed output is written to `stdout`.
- Non-zero exit codes surface `stderr` directly in MetaMerge for easy debugging.

### 2. Zero-Config Single Script (No `plugin.json` needed)
Drop a single script directly into MetaMerge's `plugins/` folder using the naming convention:
- `unpack-<ext>.<runner>` (e.g. `unpack-xlsx.py`)
- `prediff-<ext>.<runner>` (e.g. `prediff-log.js`)
- `script-<name>.<runner>` (e.g. `script-sort_lines.ps1`)

Supported auto-detected runners: `.py`, `.js` / `.mjs`, `.ps1`, `.sh`, `.bat` / `.cmd`, `.exe`.

## 🤝 Submitting a Plugin to the Official Registry
See [CONTRIBUTING.md](./CONTRIBUTING.md) to register your plugin via Pull Request.

## 📜 License
MIT License
