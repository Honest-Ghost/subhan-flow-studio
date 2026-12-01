# Upstream and local changes
Source: https://github.com/GTAI-1/flow-mcp (ISC per package.json). Vendored at commit **770e001** ("Flow's November update: Flow Agent switch, Omni 1.2 Flash and its length slider", 2026-11-21). Previously 84b548f. Only source files are vendored (no node_modules, dist, Chrome profiles or tokens).
`src/` is **identical to upstream**: upstream now has the Agent-button fix, the Omni 1.2 Flash Length-slider driver (duration 3-15 s) and the newer Kokoro/presenter/captions work, so the earlier local flow.ts patches were dropped (2026-12-02).
The only local change is cosmetic Studio defaults in `studio/index.html` (`LOCAL_PATCHES.diff`): title, project folder `S01E01_ep1`, default shot settings Omni 1.2 Flash / 360p / 15 s, localStorage key.
Build: `npm install && npm run build`. Run: `node dist/studio.js` (env FLOW_MCP_PORT, FLOW_MCP_CDP_PORT, FLOW_MCP_HOME). New dependencies since 84b548f (`@huggingface/transformers`, `kokoro-js`) are large: install deliberately.
To update later: clone upstream, copy `src/`, `studio/`, root docs and `package*.json` over this folder, re-apply `LOCAL_PATCHES.diff` with `git apply`.
