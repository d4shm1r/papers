"""Hexagon (hexagonmath.org) sweep: download all work metadata via /api/v1/works, then filter locally.
Usage: python3 -I plan/hexagon_sweep.py dl OUT.json ; python3 -I plan/hexagon_sweep.py filter OUT.json  (LITERATURE §24)."""
import sys
import json, re, collections, time, urllib.request, urllib.parse
if sys.argv[1] == "dl":
    sys.argv = sys.argv[1:]
    out = sys.argv[1]
    works, cursor = [], None
    while True:
        q = {"limit": "100"}
        if cursor: q["cursor"] = cursor
        url = "https://hexagonmath.org/api/v1/works?" + urllib.parse.urlencode(q)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (literature sweep)"})
        d = json.load(urllib.request.urlopen(req, timeout=60))
        works += d["works"]
        cursor = d["page"].get("next_cursor") if d["page"].get("has_more") else None
        print(len(works), works[-1]["identifier"], works[-1]["createdAt"], file=sys.stderr, flush=True)
        if not cursor or not d["works"]: 
            print("keys:", [k for k in d if k != "works"], {k: d[k] for k in d if k != "works"}, file=sys.stderr); break
        time.sleep(0.7)
    json.dump(works, open(out, "w"))
else:
    sys.argv = sys.argv[1:]
    W = json.load(open(sys.argv[1]))
    c = collections.Counter(w["subject"] for w in W); print(c.most_common(45))
    SUBJ = {"math.DS","math.CV","math.CA","math.LO","math.FA","math.NA","math.GM","math.HO","cs.LO","math.SP"}
    KW = r"tetrat|kneser\b(?! graph)|abel (function|equation)|schr[öo]der|koenigs|k[öo]nigs|denjoy|wolff|half[- ]?exp|fractional iter|iterative root|functional root|super ?log|slog|ackermann|hyperoperat|pentation|fatou coord|parabolic (implosion|fixed)|horn map|mather invariant|[ée]calle|exponential map|exponential family|\\lambda ?e\^|e\^\{?z|e\^\{?x|transexponential|o-minimal|hardy field|transseries|julia set|iterat(e|ion) of|embedding (in|into) a flow|flow embedding|continuous iteration|translation equation|conjugac|linearization|lattes|line field|hyperbolicity|escaping|entire (function|map)|transcendental|szekeres|kopell|lambert|superfunction|iteration theory|dulac"
    rx = re.compile(KW, re.I)
    hits=[]
    for w in W:
        s = set([w["subject"]] + (w.get("crossListSubjects") or []))
        t = (w["title"] or "") + " " + (w["abstract"] or "") + " " + " ".join(w.get("tags") or [])
        m = rx.findall(t)
        if m and (s & SUBJ or re.search(r"tetrat|kneser|abel function|half[- ]?exp|fractional iter|iterative root|super ?log|hyperoperat|fatou coord|transexponential|superfunction", t, re.I)):
            hits.append((w["identifier"], w["createdAt"][:10], w["subject"], w["title"], sorted(set(x if isinstance(x,str) else x[0] for x in m))))
    hits.sort()
    print(len(hits))
    for h in hits: print(h[0], h[1], h[2], "|", h[3][:110], "|", ",".join(h[4])[:80])
