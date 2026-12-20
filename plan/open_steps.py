#!/usr/bin/env python3
"""open_steps.py -- the open frontier of the proof registry (2026-12-20).  Read-only.

Companion of papers/open-steps.md.  The registry (~/book/strategy-tree/registry.yaml) is an append-only log: a node keeps
the status it was recorded with, and its later closing is written as a pointer (discharged_by / superseded_by) to another
node.  So the status column does not say what is open now.  This script follows the pointers:

    settled(n)  iff  status(n) is final, or n has closing pointers and every one of them leads to a settled node.
    frontier    =    the nodes that are not settled.

corrected_by is NOT a closing pointer (a corrected step can still be open); it is only displayed.

Run:  python3 plan/open_steps.py                  frontier of the working copy
      python3 plan/open_steps.py --at COMMIT      the same for a committed version of ~/book
      python3 plan/open_steps.py --goal G259      restricted to the ancestors of one node
      python3 plan/open_steps.py --history        one line per committed version: the count against the frontier
"""
import argparse, collections, os, subprocess
import yaml

BOOK = os.path.expanduser("~/book")
PATH = "strategy-tree/registry.yaml"
UNRESOLVED = {"OPEN", "PARTIAL", "CONJECTURE"}


def git(*a):
    return subprocess.run(["git", *a], cwd=BOOK, capture_output=True, text=True, check=True).stdout


def load(commit=None):
    text = git("show", f"{commit}:{PATH}") if commit else open(os.path.join(BOOK, PATH)).read()
    return {n["id"]: n for n in yaml.safe_load(text)}


def closers(n):
    out = []
    for key in ("discharged_by", "superseded_by"):
        v = n.get(key)
        out += [str(x) for x in (v if isinstance(v, list) else [v] if v else [])]
    return out


def settled(N, i, seen=frozenset()):
    """A missing target or a pointer cycle counts as not settled (the cautious side)."""
    if i not in N or i in seen:
        return False
    if N[i]["status"] not in UNRESOLVED:
        return True
    c = closers(N[i])
    return bool(c) and all(settled(N, j, seen | {i}) for j in c)


def ancestors(N, goal):
    todo, out = [goal], set()
    while todo:
        x = todo.pop()
        if x in out:
            continue
        out.add(x)
        todo += [str(y) for y in (N[x]["depends_on"] or [])]
    return out


def summary(N, scope=None):
    ids = [i for i in N if scope is None or i in scope]
    unresolved = [i for i in ids if N[i]["status"] in UNRESOLVED]
    frontier = [i for i in unresolved if not settled(N, i)]
    blocking = [i for i in frontier if N[i]["criticality"] == "blocking"]
    proved = sum(N[i]["status"] == "PROVED" for i in ids)
    return ids, proved, unresolved, frontier, blocking


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--at"); ap.add_argument("--goal"); ap.add_argument("--history", action="store_true")
    a = ap.parse_args()
    if a.history:
        print("commit   date        nodes  proved share  unresolved by status  frontier  blocking")
        for line in reversed(git("log", "--format=%h %cs", "--", PATH).splitlines()):
            h, d = line.split()
            ids, p, u, f, b = summary(load(h))
            print(f"{h}  {d}  {len(ids):5d}  {100 * p / len(ids):10.1f} %  {len(u):20d}  {len(f):8d}  {len(b):8d}")
        return
    N = load(a.at)
    ids, p, u, f, b = summary(N, ancestors(N, a.goal) if a.goal else None)
    print(f"{len(ids)} nodes; {p} PROVED ({100 * p / len(ids):.1f} %, not a measure of progress); "
          f"{len(u)} unresolved by status; frontier {len(f)}, of which {len(b)} blocking")
    users = collections.Counter(str(y) for n in N.values() for y in (n["depends_on"] or []))
    for i in sorted(f, key=lambda i: (N[i]["criticality"] != "blocking", -users[i])):
        n = N[i]
        extra = f", corrected by {n['corrected_by']}" if n.get("corrected_by") else ""
        print(f"\n{i}  [{n['status']}, {n['criticality']}, used by {users[i]}{extra}]")
        print("   " + " ".join(str(n["statement"]).split())[:240])


if __name__ == "__main__":
    main()
