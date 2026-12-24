#!/usr/bin/env python3
"""Regenerate the project list in README.md from projects.toml and the GitHub API.

The list goes between the START and END markers in README.md; the rest of the
README is left as written. Repositories come from GET /users/{user}/repos,
which returns public repositories only, so a private name reaches the page only
when it is written under [[group.private]] in projects.toml, even when
GITHUB_TOKEN belongs to the user.

    GITHUB_TOKEN=... python3 scripts/update_readme.py          # rewrite README.md
    GITHUB_TOKEN=... python3 scripts/update_readme.py --check  # exit 1 if stale
"""

from __future__ import annotations

import json
import os
import sys
import tomllib
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CONFIG = ROOT / "projects.toml"
START = "<!-- projects:start -->"
END = "<!-- projects:end -->"


def api(path: str):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "profile-readme-updater",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def public_repos(user: str) -> dict[str, dict]:
    repos: dict[str, dict] = {}
    page = 1
    while True:
        batch = api(f"/users/{user}/repos?type=owner&per_page=100&page={page}")
        for repo in batch:
            if not repo.get("private"):
                repos[repo["name"]] = repo
        if len(batch) < 100:
            return repos
        page += 1


def latest_release(full_name: str) -> dict | None:
    try:
        return api(f"/repos/{full_name}/releases/latest")
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|")


def row(repo: dict, descriptions: dict[str, str]) -> str:
    name = repo["name"]
    desc = descriptions.get(name) or repo.get("description") or ""
    if repo.get("archived"):
        desc = f"(archived) {desc}"
    lang = repo.get("language") or ""
    release = latest_release(repo["full_name"])
    tag = f"[{cell(release['tag_name'])}]({release['html_url']})" if release else ""
    pushed = repo["pushed_at"][:10]
    return f"| [{name}]({repo['html_url']}) | {cell(desc)} | {lang} | {tag} | {pushed} |"


def private_row(entry: dict) -> str:
    desc = cell(entry.get("description", ""))
    return f"| {cell(entry['name'])} (private) | {desc} | {entry.get('language', '')} |  |  |"


def table(
    title: str,
    repos: list[dict],
    descriptions: dict[str, str],
    private: list[dict] | None = None,
) -> list[str]:
    repos = sorted(repos, key=lambda r: r["pushed_at"], reverse=True)
    lines = [
        f"### {title}",
        "",
        "| Repository | Description | Language | Release | Last push |",
        "|---|---|---|---|---|",
    ]
    lines += [row(r, descriptions) for r in repos]
    lines += [private_row(entry) for entry in private or []]
    lines.append("")
    return lines


def render(config: dict) -> str:
    user = config["user"]
    exclude = set(config.get("exclude", []))
    descriptions = config.get("descriptions", {})
    repos = public_repos(user)

    lines: list[str] = []
    grouped: set[str] = set()
    for group in config.get("group", []):
        members = []
        for name in group["repos"]:
            grouped.add(name)
            if name in exclude:
                continue
            if name not in repos:
                print(f"skip {name}: not a public repository of {user}", file=sys.stderr)
                continue
            members.append(repos[name])
        private = group.get("private", [])
        if members or private:
            lines += table(group["title"], members, descriptions, private)

    cutoff = datetime.now(timezone.utc) - timedelta(days=config.get("recent_days", 90))
    others = [
        r
        for name, r in repos.items()
        if name not in grouped
        and name not in exclude
        and not r.get("fork")
        and not r.get("archived")
        and datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00")) >= cutoff
    ]
    if others:
        lines += table("Other recent work", others, descriptions)

    return "\n".join(lines).rstrip("\n")


def main() -> int:
    config = tomllib.loads(CONFIG.read_text(encoding="utf-8"))
    text = README.read_text(encoding="utf-8")
    head, sep, rest = text.partition(START)
    _, sep2, tail = rest.partition(END)
    if not sep or not sep2:
        print(f"README.md needs both {START} and {END}", file=sys.stderr)
        return 2
    new = f"{head}{START}\n{render(config)}\n{END}{tail}"
    if "--check" in sys.argv[1:]:
        return 0 if new == text else 1
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README.md updated")
    else:
        print("README.md unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
