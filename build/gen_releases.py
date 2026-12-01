#!/usr/bin/env python3
"""Generate build/releases.json from the odooclaw CHANGELOG.md.

The changelog page is generated from this file at build time (IA 10.2:
the build fails rather than publishing a stale page). Re-run after each
release:  python3 build/gen_releases.py /path/to/odooclaw/odooclaw/docs/CHANGELOG.md
"""
import json, os, re, sys

def parse(path):
    text = open(path, encoding="utf-8").read()
    # split on "## [x.y.z] - YYYY-MM-DD" headers
    parts = re.split(r"\n## \[", text)
    releases = []
    for part in parts[1:]:
        m = re.match(r"([\d.]+)\] - (\d{4}-\d{2}-\d{2})", part)
        if not m:
            continue
        ver, date = m.group(1), m.group(2)
        body = part[m.end():]
        sections = {}
        cur = None
        for line in body.splitlines():
            h = re.match(r"### (.+)", line.strip())
            if h:
                cur = h.group(1).strip().lower()
                sections[cur] = []
                continue
            b = re.match(r"- (.+)", line.strip())
            if b and cur:
                sections[cur].append(b.group(1).strip())
        releases.append({"version": ver, "date": date, "sections": sections})
    releases.sort(key=lambda r: [int(x) for x in r["version"].split(".")], reverse=True)
    return releases

def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: gen_releases.py <CHANGELOG.md> [odooclaw git repo]")
    releases = parse(sys.argv[1])
    if len(sys.argv) == 3:
        import subprocess
        repo = sys.argv[2]
        out = subprocess.run(
            ["git", "-C", repo, "tag", "--list", "v*"],
            capture_output=True, text=True, check=True).stdout.split()
        tag_dates = {}
        for t in out:
            if not re.match(r"^v\d+\.\d+\.\d+$", t):
                continue
            d = subprocess.run(
                ["git", "-C", repo, "log", "-1", "--format=%as", t],
                capture_output=True, text=True, check=True).stdout.strip()
            tag_dates[t.lstrip("v")] = d
        have = {r["version"] for r in releases}
        for ver, date in sorted(tag_dates.items(), key=lambda kv: [int(x) for x in kv[0].split(".")]):
            if ver not in have:
                releases.append({"version": ver, "date": date, "sections": {}})
        releases.sort(key=lambda r: [int(x) for x in r["version"].split(".")], reverse=True)
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "releases.json")
    json.dump(releases, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"wrote {out_path}: {len(releases)} releases, newest {releases[0]['version']}")

if __name__ == "__main__":
    main()
