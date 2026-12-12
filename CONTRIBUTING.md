# Contributing to MetaMerge Plugins

We welcome community plugins via Pull Requests!

## Submission Checklist

1. **Create your plugin repository** (or add an official starter plugin under `plugins/`):
   - Include a valid `plugin.json` manifest at the root (or in your plugin directory).
   - Provide a clear `README.md` and permissive OSS license (MIT / Apache-2.0 recommended).
   - Avoid unexpected network calls or destructive filesystem operations.
2. **Add an entry to `registry.json`**:
   ```json
   {
     "id": "your-github-id/your-plugin-name",
     "name": "Your Plugin Name",
     "kind": "unpack",
     "description": "Short description of what your plugin does.",
     "version": "0.1.0",
     "author": "your-github-id",
     "extensions": [".xlsx"],
     "repository": "https://github.com/your-github-id/your-plugin-name",
     "runtime": "cli",
     "verified": false
   }
   ```
   *(Future `.wasm` sandboxed plugins can set `"runtime": "wasm"`.)*
3. **Open a Pull Request** to `mahorobalab/meta-merge-plugins`. Maintainers will review the code/manifest and merge it into the official registry.
