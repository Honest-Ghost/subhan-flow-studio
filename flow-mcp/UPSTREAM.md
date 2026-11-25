# Upstream and local changes
Source: https://github.com/GTAI-1/flow-mcp (ISC per package.json), copied at commit 84b548f. Only source files are vendored (no node_modules, dist, Chrome profiles or tokens).
Local changes on top of 84b548f are in `LOCAL_PATCHES.diff`: (1) composer "Agent" button matcher `/^(Flow )?Agent$/` in `src/flow.ts` after Flow replaced the button with an icon (2026-11-20); (2) Studio defaults for this project (folder `S01E01_ep1`, model Veo 3.1 - Lite, tab title) in `studio/index.html`.
Build: `npm install && npm run build`. Run: `node dist/studio.js` (env FLOW_MCP_PORT, FLOW_MCP_CDP_PORT, FLOW_MCP_HOME).
