#!/usr/bin/env python3
"""Autonomous estate watch for the software proof family.

Runs on a schedule (24/7). For every repo in the register:

  1. reads the repo's default-branch head pin via the GitHub API;
  2. compares it against the pin recorded in the watch register;
  3. on a moved pin, appends a watch delta to that repo's census file
     (creating a stub if none exists) stating the movement, the file
     and Lean-file counts at the fresh head, and that a full
     theorem-level re-census is owed;
  4. discovers new family repos (software-* under clpi) and adds them
     to the register, expanding coverage autonomously;
  5. commits the register and census deltas to an auto branch and
     opens or updates a pull request.

The full theorem-level census itself stays a human or AI lane: this
watch never fabricates theorem-level claims, only records pin
movements and the owed marks, in the family's own convention.
"""

import datetime as dt
import json
import os
import pathlib
import subprocess
import sys

ORG = "clpi"
ROOT = pathlib.Path(__file__).resolve().parent.parent
REGISTER = ROOT / "watch-register.json"
CENSUS = ROOT / "census"


def gh(*args):
    return subprocess.run(
        ["gh", *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def api(path):
    return json.loads(gh("api", path))


def discover():
    repos = json.loads(
        gh("repo", "list", ORG, "--limit", "1000", "--json", "name")
    )
    return sorted(r["name"] for r in repos if r["name"].startswith("software-"))


def load_register():
    if REGISTER.exists():
        return json.loads(REGISTER.read_text())
    return {}


def repo_pin(name):
    info = api(f"repos/{ORG}/{name}")
    branch = info.get("default_branch")
    if not branch:
        return None
    head = api(f"repos/{ORG}/{name}/commits/{branch}")
    return head["sha"]


def tree_counts(name, pin):
    try:
        tree = api(f"repos/{ORG}/{name}/git/trees/{pin}?recursive=1")
    except subprocess.CalledProcessError:
        return None, None
    paths = [e["path"] for e in tree.get("tree", []) if e["type"] == "blob"]
    return len(paths), sum(1 for p in paths if p.endswith(".lean"))


def delta_text(name, old, new, files, lean_files):
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d, %H:%M UTC")
    counts = ""
    if files is not None:
        counts = (
            f" Mechanical counts at the fresh head by the auto watch: "
            f"{files} files in the tree, {lean_files} of them Lean."
        )
    return (
        f"\n## Watch delta — {stamp}, the autonomous lane\n\n"
        f"The auto watch recorded the live head of {ORG}/{name} moved from "
        f"`{old}` to `{new}`.{counts} A full theorem-level re-census at the "
        f"fresh head is owed; the pin in the ledger moves with it or the run "
        f"record says why not.\n"
    )


def main():
    register = load_register()
    names = discover()
    added, moved = [], []
    for name in names:
        if name not in register:
            register[name] = {"pin": None, "first_seen": None}
            added.append(name)
        entry = register[name]
        pin = repo_pin(name)
        if pin is None:
            continue
        if entry["pin"] is None:
            entry["pin"] = pin
            if entry["first_seen"] is None:
                entry["first_seen"] = (
                    dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
                )
            continue
        if pin != entry["pin"]:
            files, lean_files = tree_counts(name, pin)
            census_file = CENSUS / f"{name}.md"
            if census_file.exists():
                text = census_file.read_text()
                # one delta per movement; skip if already recorded
                if f"to `{pin}`" not in text:
                    census_file.write_text(
                        text.rstrip()
                        + "\n"
                        + delta_text(name, entry["pin"], pin, files, lean_files)
                    )
            else:
                census_file.write_text(
                    f"# Census — {name}\n\n"
                    f"No theorem-level census has been written yet. "
                    + delta_text(name, entry["pin"], pin, files, lean_files)
                )
            moved.append(name)
            entry["pin"] = pin
    if not (added or moved):
        print("no register changes")
        return
    register = dict(sorted(register.items()))
    REGISTER.write_text(json.dumps(register, indent=2) + "\n")
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M")
    summary = f"auto watch {stamp}: {len(moved)} moved, {len(added)} added"
    branch = "watch/auto"
    # Refresh the remote ref first: a fresh CI checkout has no up-to-date
    # remote-tracking ref for watch/auto, which makes --force-with-lease fail
    # with stale info (the failure mode of the first live CI runs).
    subprocess.run(
        ["git", "fetch", "origin",
         "+refs/heads/watch/auto:refs/remotes/origin/watch/auto"],
        cwd=ROOT,
        check=False,
    )
    subprocess.run(["git", "checkout", "-B", branch, "origin/master"], cwd=ROOT, check=True)
    subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
    subprocess.run(
        ["git", "-c", "user.name=autonomous-watch", "-c",
         "user.email=watch@users.noreply.github.com",
         "-c", "commit.gpgsign=false",
         "commit", "-m", summary],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        ["git", "push", "-u", "origin", branch, "--force-with-lease"],
        cwd=ROOT,
        check=True,
    )
    prs = json.loads(
        gh("pr", "list", "--repo", f"{ORG}/software-is-a-closed-loop",
           "--state", "open", "--json", "number,headRefName")
    )
    existing = [p["number"] for p in prs if p["headRefName"] == branch]
    body = (
        "Autonomous estate watch run.\n\n"
        f"- Repos added to the register: {', '.join(added) or 'none'}\n"
        f"- Pins moved (deltas appended to their census files): "
        f"{', '.join(moved) or 'none'}\n"
        "\nEach movement records a full re-census as owed, per the family's "
        "standing convention. Theorem-level claims are never fabricated by "
        "the watch; only the human or AI census lane writes those."
    )
    if existing:
        gh("pr", "edit", str(existing[0]),
           "--repo", f"{ORG}/software-is-a-closed-loop",
           "--title", f"Auto estate watch {stamp}",
           "--body", body)
        print(f"updated PR #{existing[0]}")
    else:
        url = gh(
            "pr", "create", "--repo", f"{ORG}/software-is-a-closed-loop",
            "--head", branch, "--title", f"Auto estate watch {stamp}",
            "--body", body,
        )
        print(f"opened {url}")


if __name__ == "__main__":
    sys.exit(main())
