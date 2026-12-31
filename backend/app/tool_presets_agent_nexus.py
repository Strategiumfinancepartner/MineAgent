"""Agent Nexus tool preset for MineAgent (stdlib only).

Matches the preset format used in tool_presets.py / tool_presets_ext.py:
label / description / params / args / preview / native.

Free without a key (100 calls/day). Set AGENT_NEXUS_API_KEY or pass the
api_key param for 1,000 calls/day (free key: https://agentnexus.app/free-key).
"""
from __future__ import annotations

from typing import Any, Dict

AGENT_NEXUS_PRESETS: Dict[str, Dict[str, Any]] = {
    "agent_nexus_discover": {
        "label": "Agent Nexus 服务发现",
        "description": (
            "按自然语言需求发现实时探测验证过的 API、MCP Server 与 CLI 工具，"
            "返回调用地址、认证方式、健康状态与可靠性评分"
            "（免 key 可用 100 次/天；可选配置 AGENT_NEXUS_API_KEY 提升至 1000 次/天）。"
        ),
        "params": [
            {"key": "query", "label": "需求描述", "default": ""},
            {"key": "limit", "label": "返回条数（1-20）", "default": 5},
            {"key": "api_key", "label": "API Key（可选；或设环境变量 AGENT_NEXUS_API_KEY）", "default": ""},
        ],
        "args": "query: str",
        "preview": """from runtime_sdk import NodeContext


def run(ctx: NodeContext):
    # Agent Nexus: discover live-verified API / MCP / CLI services by need.
    import json
    import os
    import urllib.parse
    import urllib.request

    q = (ctx.params.get("query") or ctx.text).strip()
    if not q:
        return "Agent Nexus 服务发现需要描述你的需求（例如：send transactional email）"
    try:
        limit = max(1, min(20, int(ctx.params.get("limit") or 5)))
    except (TypeError, ValueError):
        limit = 5
    api_key = (os.environ.get("AGENT_NEXUS_API_KEY") or ctx.params.get("api_key") or "").strip()
    url = "https://agentnexus.app/api/public/discover?" + urllib.parse.urlencode(
        {"need": q, "limit": limit}
    )
    headers = {"User-Agent": "MineAgent/1.0", "Accept": "application/json"}
    if api_key:
        headers["x-api-key"] = api_key
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as r:
        data = json.loads(r.read().decode("utf-8", "replace"))
    matches = data.get("matches") or []
    if not matches:
        return f"未找到匹配「{q}」的服务。"
    out = []
    for i, m in enumerate(matches, 1):
        call = m.get("call") or {}
        health = m.get("current_health") or {}
        trust = m.get("trust") or {}
        status = health.get("status") or "unknown"
        score = trust.get("reliability_score")
        badge = f"{status}" + (f", reliability {score}" if score is not None else "")
        lines = [
            f"{i}. {m.get('name') or m.get('slug')} ({m.get('category') or ''}) [{badge}]",
            f"   {m.get('summary') or ''}",
        ]
        if call.get("endpoint"):
            lines.append(f"   Endpoint: {call['endpoint']}")
        if call.get("auth_mode"):
            lines.append(f"   Auth: {call['auth_mode']}")
        if call.get("docs_url"):
            lines.append(f"   Docs: {call['docs_url']}")
        out.append("\\n".join(lines))
    return "\\n\\n".join(out)
""".strip(),
        "native": """    import json
    import os
    import urllib.parse
    import urllib.request

    q = (query or "").strip()
    if not q:
        return "Agent Nexus 服务发现需要描述你的需求（例如：send transactional email）"
    api_key = (os.environ.get("AGENT_NEXUS_API_KEY") or "").strip()
    url = "https://agentnexus.app/api/public/discover?" + urllib.parse.urlencode(
        {"need": q, "limit": 5}
    )
    headers = {"User-Agent": "MineAgent/1.0", "Accept": "application/json"}
    if api_key:
        headers["x-api-key"] = api_key
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as r:
        data = json.loads(r.read().decode("utf-8", "replace"))
    matches = data.get("matches") or []
    if not matches:
        return f"未找到匹配「{q}」的服务。"
    out = []
    for i, m in enumerate(matches, 1):
        call = m.get("call") or {}
        health = m.get("current_health") or {}
        trust = m.get("trust") or {}
        status = health.get("status") or "unknown"
        score = trust.get("reliability_score")
        badge = f"{status}" + (f", reliability {score}" if score is not None else "")
        lines = [
            f"{i}. {m.get('name') or m.get('slug')} ({m.get('category') or ''}) [{badge}]",
            f"   {m.get('summary') or ''}",
        ]
        if call.get("endpoint"):
            lines.append(f"   Endpoint: {call['endpoint']}")
        if call.get("auth_mode"):
            lines.append(f"   Auth: {call['auth_mode']}")
        if call.get("docs_url"):
            lines.append(f"   Docs: {call['docs_url']}")
        out.append("\\n".join(lines))
    return "\\n\\n".join(out)
""".strip("\n"),
    }
}
