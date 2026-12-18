#!/usr/bin/env python3
"""Generate ROADMAP.md from live Zion-sewers issue data.

Reads open issues per repo through the legacy GitHub connector CLI
(PAT route), groups children under type:epic parents via the
sub-issues API, and writes a deterministic roadmap. Orphans are
counted and listed, never silently parented.
"""
import json, subprocess, collections, datetime, pathlib, sys
GH = str(pathlib.Path.home() / "workspace/custom-connectors/custom.legacy-github/bin/gh")
REPOS = ["agentgate", "arena", "rat", "sieve", "night-rick", "pipeburst", "laughtrack", "harness"]

def gh(path):
    p = subprocess.run([GH, "GET", path], capture_output=True, text=True, timeout=120)
    return json.loads(p.stdout)

def open_issues(repo):
    out = []
    for page in range(1, 6):
        d = gh(f"/repos/Zion-sewers/{repo}/issues?state=open&per_page=100&page={page}")
        out += [i for i in d if "pull_request" not in i]
        if len(d) < 100:
            break
    return out

def label(issue, prefix):
    for l in issue["labels"]:
        if l["name"].startswith(prefix):
            return l["name"]
    return None

def main():
    lines = ["# Zion-sewers roadmap", "",
             "Generated from live issue data by `scripts/generate_roadmap.py`.",
             "Do not edit by hand. Regenerate weekly or after a taxonomy change.", ""]
    total = collections.Counter()
    for repo in REPOS:
        issues = open_issues(repo)
        by_num = {i["number"]: i for i in issues}
        epics = [i for i in issues if label(i, "type:") == "type:epic"]
        children = {}
        parented = set()
        for e in epics:
            subs = gh(f"/repos/Zion-sewers/{repo}/issues/{e['number']}/sub_issues?per_page=100")
            kids = [s["number"] for s in subs if s["number"] in by_num]
            children[e["number"]] = kids
            parented.update(kids)
        orphans = [i for i in issues if label(i, "type:") != "type:epic" and i["number"] not in parented]
        counts = collections.Counter(label(i, "type:") or "untyped" for i in issues)
        total.update(counts); total["orphans"] += len(orphans); total["issues"] += len(issues)
        lines += [f"## {repo}", "",
                  f"Open issues: {len(issues)}. " +
                  ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) +
                  f". Orphans: {len(orphans)}.", ""]
        nxt = sorted([i for i in issues if label(i, "type:") != "type:epic"],
                     key=lambda i: (label(i, "P") or "P9", i["number"]))[:3]
        if nxt:
            lines.append("Next three units:")
            for i in nxt:
                lines.append(f"- #{i['number']} [{label(i,'type:') or 'untyped'} {label(i,'P') or ''}] {i['title']}")
            lines.append("")
        for e in sorted(epics, key=lambda x: x["number"]):
            kids = children.get(e["number"], [])
            lines.append(f"### Epic #{e['number']}: {e['title']} ({len(kids)} children)")
            for n in sorted(kids):
                i = by_num[n]
                lines.append(f"- #{n} [{label(i,'type:') or 'untyped'} {label(i,'P') or ''} {label(i,'office:') or ''}] {i['title']}")
            lines.append("")
        if orphans:
            lines.append("### Orphans (no genuine epic fit)")
            for i in sorted(orphans, key=lambda x: x["number"]):
                lines.append(f"- #{i['number']} [{label(i,'type:') or 'untyped'} {label(i,'P') or ''}] {i['title']}")
            lines.append("")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    lines.insert(4, f"Last generated: {stamp}. Totals: {total['issues']} open issues, "
                    f"{total['type:epic']} epics, {total['orphans']} orphans.")
    lines.insert(5, "")
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "ROADMAP.md")
    out.write_text("\n".join(lines) + "\n")
    print(json.dumps(dict(total)))

if __name__ == "__main__":
    main()
