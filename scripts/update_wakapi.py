#!/usr/bin/env python3
"""Sync coding time telemetry from Wakapi into README.md and README.pt-br.md.

Uses only the Python standard library so GitHub Actions executes with zero
third-party dependencies. Requires the WAKAPI_API_KEY environment variable
(stored as a repository secret in GitHub Actions).
"""

from __future__ import annotations

import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

START_MARKER = "<!-- WAKAPI:START -->"
END_MARKER = "<!-- WAKAPI:END -->"
DEFAULT_API_URL = "https://wakapi.dev/api/compat/wakatime/v1"
DEFAULT_RANGE = "last_30_days"
BAR_WIDTH = 24
MAX_ITEMS = 6

REPO_ROOT = Path(__file__).resolve().parent.parent

LABELS = {
    "en": {
        "header": "Wakapi Coding Telemetry",
        "range_map": {
            "last_7_days": "Last 7 Days",
            "last_30_days": "Last 30 Days",
            "last_6_months": "Last 6 Months",
            "last_year": "Last Year",
            "all_time": "All Time",
        },
        "total": "Total",
        "daily_avg": "Daily Avg",
        "top_langs": "Top Languages",
        "top_editors": "Top Editors",
        "updated": "Updated",
        "no_data": "No coding activity recorded in this window.",
    },
    "pt": {
        "header": "Telemetria de Código (Wakapi)",
        "range_map": {
            "last_7_days": "Últimos 7 Dias",
            "last_30_days": "Últimos 30 Dias",
            "last_6_months": "Últimos 6 Meses",
            "last_year": "Último Ano",
            "all_time": "Todo o Período",
        },
        "total": "Total",
        "daily_avg": "Média Diária",
        "top_langs": "Principais Linguagens",
        "top_editors": "Editores",
        "updated": "Atualizado em",
        "no_data": "Nenhuma atividade registrada neste período.",
    },
}


def build_auth_header(api_key: str) -> str:
    """Return a WakaTime/Wakapi-compatible HTTP Basic authorization header."""
    encoded = base64.b64encode(api_key.encode("utf-8")).decode("ascii")
    return f"Basic {encoded}"


def fetch_wakapi_stats(api_url: str, api_key: str, stats_range: str) -> dict[str, Any]:
    """Fetch user statistics from the Wakapi WakaTime-compatible endpoint."""
    endpoint = f"{api_url.rstrip('/')}/users/current/stats/{stats_range}"
    request = urllib.request.Request(
        endpoint,
        headers={
            "Authorization": build_auth_header(api_key),
            "Accept": "application/json",
            "User-Agent": "PedroCrqs-Profile-Sync/1.0",
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return payload.get("data", payload)


def render_bar(percent: float, width: int = BAR_WIDTH) -> str:
    """Render a clean Unicode block bar for a percentage in [0, 100]."""
    clamped = max(0.0, min(100.0, percent))
    filled = round((clamped / 100.0) * width)
    return "█" * filled + "░" * (width - filled)


def format_items(items: list[dict[str, Any]], limit: int = MAX_ITEMS) -> list[str]:
    """Format Wakapi language or editor items into aligned monospace rows."""
    lines: list[str] = []
    for item in items[:limit]:
        name = str(item.get("name", "Unknown"))[:16]
        text = str(item.get("text", "0 mins"))[:14]
        percent = float(item.get("percent", 0.0))
        lines.append(f"{name:<16} {text:<14} {render_bar(percent)}  {percent:5.1f}%")
    return lines


def render_block(data: dict[str, Any], stats_range: str, lang: str) -> str:
    """Render the fenced text block injected between Wakapi markers."""
    copy = LABELS[lang]
    range_label = copy["range_map"].get(stats_range, stats_range)
    total_text = str(data.get("human_readable_total", "0 mins"))
    daily_text = str(data.get("human_readable_daily_average", "0 mins"))
    languages = data.get("languages") or []
    editors = data.get("editors") or []
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    lines = [
        f"{copy['header']} · {range_label}",
        f"{copy['total']}: {total_text}   |   {copy['daily_avg']}: {daily_text}",
        "─" * 64,
    ]

    if not languages:
        lines.append(copy["no_data"])
    else:
        lines.append(f"{copy['top_langs']}:")
        lines.extend(format_items(languages, limit=MAX_ITEMS))

    if editors:
        lines.append("")
        lines.append(f"{copy['top_editors']}:")
        lines.extend(format_items(editors, limit=3))

    lines.append("─" * 64)
    lines.append(f"{copy['updated']}: {updated}")

    body = "\n".join(lines)
    return f"{START_MARKER}\n```text\n{body}\n```\n{END_MARKER}"


def update_markdown_file(path: Path, replacement: str) -> bool:
    """Replace content between Wakapi markers in a Markdown file."""
    if not path.exists():
        return False

    original = path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        flags=re.DOTALL,
    )
    if not pattern.search(original):
        print(f"Skipping {path.name}: markers not found.", file=sys.stderr)
        return False

    updated = pattern.sub(replacement, original, count=1)
    if updated == original:
        return False

    path.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    api_key = os.environ.get("WAKAPI_API_KEY", "").strip()
    if not api_key:
        print(
            "WAKAPI_API_KEY secret is not configured; keeping current telemetry block.",
            file=sys.stderr,
        )
        return 0

    api_url = os.environ.get("WAKAPI_API_URL", DEFAULT_API_URL).strip() or DEFAULT_API_URL
    stats_range = os.environ.get("WAKAPI_RANGE", DEFAULT_RANGE).strip() or DEFAULT_RANGE

    try:
        data = fetch_wakapi_stats(api_url, api_key, stats_range)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"Failed to fetch Wakapi telemetry: {exc}", file=sys.stderr)
        return 1

    targets = [
        (REPO_ROOT / "README.md", "en"),
        (REPO_ROOT / "README.pt-br.md", "pt"),
    ]
    changed = False
    for target_path, lang in targets:
        block = render_block(data, stats_range, lang)
        if update_markdown_file(target_path, block):
            print(f"Updated {target_path.name}")
            changed = True

    if not changed:
        print("Telemetry already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
