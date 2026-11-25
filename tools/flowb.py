r"""Tiny client for a Flow Studio server (default account B: port 8788). Usage: python -X utf8 tools/flowb.py METHOD '{json args}'
Env: FLOW_MCP_PORT (default 8788), FLOW_MCP_HOME (default ~/.flow-mcp-B)"""
import json, os, sys, urllib.request
from pathlib import Path
def call(method, args=None, port=None, home=None, timeout=900):
    port = port or os.environ.get("FLOW_MCP_PORT", "8788")
    home = Path(home or os.environ.get("FLOW_MCP_HOME", str(Path.home() / ".flow-mcp-B")))
    tok = (home / "token").read_text().strip()
    req = urllib.request.Request(f"http://127.0.0.1:{port}/api/{method}", method="POST", data=json.dumps(args or {}).encode(),
                                 headers={"content-type": "application/json", "x-flow-token": tok, "host": f"127.0.0.1:{port}"})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=timeout).read())
    except urllib.error.HTTPError as e:
        return {"HTTP": e.code, "body": e.read().decode(errors="replace")}
if __name__ == "__main__":
    print(json.dumps(call(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}), ensure_ascii=False, indent=1)[:6000])
