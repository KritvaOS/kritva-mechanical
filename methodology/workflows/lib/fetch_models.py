#!/usr/bin/env python3
"""Fetch pinned model revisions (git commit by SHA) and verify file checksums."""
import hashlib, os, subprocess, sys, yaml

src, cache = sys.argv[1], sys.argv[2]
cfg = yaml.safe_load(open(src))
bad = 0
for repo in cfg["repositories"]:
    d = os.path.join(cache, repo["cache_dir"])
    if not os.path.isdir(os.path.join(d, ".git")):
        os.makedirs(d, exist_ok=True)
        run = lambda *c: subprocess.run(["git", "-C", d, *c], check=True)
        run("init", "-q"); run("remote", "add", "origin", repo["url"])
        run("fetch", "-q", "--depth", "1", "origin", repo["commit"]); run("checkout", "-q", "FETCH_HEAD")
    head = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    if head != repo["commit"]:
        print(f"FAIL {repo['id']}: HEAD {head} != pinned {repo['commit']}"); bad += 1; continue
    for m in repo["files"]:
        p = os.path.join(d, m["path"])
        got = hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.exists(p) else "MISSING"
        ok = got == m["sha256"]
        print(("ok   " if ok else "FAIL ") + f"{repo['id']}/{m['path']}" + ("" if ok else f" sha256 {got} != {m['sha256']}"))
        bad += not ok
sys.exit(1 if bad else 0)
