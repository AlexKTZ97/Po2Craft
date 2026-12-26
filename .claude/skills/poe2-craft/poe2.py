#!/usr/bin/env python3
"""PoE2 crafting maths: live prices, roll odds, sell/craft decision, ledger. Standard library only.

  poe2.py prices REGEX                      prices in exalted (poe.ninja, softcore league)
  poe2.py item FILE|-                       read pasted Ctrl+C item text: mods, tiers, free slots
  poe2.py odds FILE|- [--floor N] [--side p|s] [--add FAMILY] [--want FAMILY,...] [--magic]
  poe2.py decide --now N --cost N --outcome P:PRICE [--outcome P:PRICE ...]
  poe2.py capital N                         set the bankroll, in exalted
  poe2.py log craft|buy|sell N "note"       record money out (craft, buy) or in (sell)
  poe2.py status                            bankroll, stage, result so far
"""
import argparse, datetime, json, os, re, subprocess, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "ledger.json")
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "poe2-craft")
LEAGUE = os.environ.get("POE2_LEAGUE", "Conquerors of Wraeclast")
POOLS = "https://github.com/Dboire9/POE2_HTC"
TYPES = ["Currency", "Essences", "Abyss", "Ritual", "Breach"]
# (bankroll below, name, max share of the bankroll in one craft)
STAGES = [(50, "0-50 ex", .10), (317, "50 ex - 1 div", .10), (3170, "1-10 div", .15), (float("inf"), "10+ div", .20)]
MIN_PROFIT = 0.30


# ---------- prices ----------
def fetch(kind):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, re.sub(r"\W+", "_", LEAGUE + "_" + kind) + ".json")
    if not (os.path.exists(f) and time.time() - os.path.getmtime(f) < 3600):
        q = urllib.parse.urlencode({"league": LEAGUE, "type": kind})
        r = urllib.request.Request("https://poe.ninja/poe2/api/economy/exchange/current/overview?" + q,
                                   headers={"User-Agent": "price-lookup/1.0"})
        body = urllib.request.urlopen(r, timeout=25).read()
        if not json.loads(body).get("lines"):
            sys.exit(f"poe.ninja has no {kind} prices for league '{LEAGUE}'")
        with open(f, "wb") as h:
            h.write(body)
    return json.load(open(f))


def prices(pattern):
    rows = []
    for kind in TYPES:
        d = fetch(kind)
        ex = d["core"]["rates"]["exalted"]          # exalted per divine; line values are in divine
        names = {i["id"]: i["name"] for i in d["items"] + d["core"]["items"]}
        for l in d["lines"]:
            n = names.get(l["id"], l["id"])
            if l.get("primaryValue") and re.search(pattern, n, re.I):
                rows.append((n, l["primaryValue"] * ex, l.get("volumePrimaryValue") or 0))
    for n, v, vol in sorted(set(rows), key=lambda r: r[1]):
        print(f"{v:10.2f} ex  {n}" + ("   THIN MARKET, check in game" if vol < 5 else ""))
    if not rows:
        print("no match")


# ---------- modifier pools ----------
def pools():
    d = os.path.join(CACHE, "pools")
    if not os.path.isdir(os.path.join(d, ".git")):
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(["git", "clone", "-q", "--depth", "1", POOLS, d], check=True, cwd="/",
                       env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"})
    elif time.time() - os.path.getmtime(os.path.join(d, ".git", "HEAD")) > 86400:
        if subprocess.run(["git", "-C", d, "pull", "-q", "--ff-only"]).returncode == 0:
            os.utime(os.path.join(d, ".git", "HEAD"))
        else:
            print("WARNING: could not refresh the modifier pools, using the cached copy")
    patch = json.load(open(os.path.join(d, "data", "shipped-patch.json")))["patch"]
    load = lambda n: json.load(open(os.path.join(d, "data", "patches", patch, n)))
    return {b["id"]: b for b in load("base_items.json")["items"]}, load("mods.json")["mods"]


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"\d+(?:\.\d+)?", "#", s)).strip().lower()


def read_item(src):
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    bases, mods = pools()
    rarity = re.search(r"Rarity:\s*(\w+)", text)
    ilvl = re.search(r"Item Level:\s*(\d+)", text)
    if not rarity or not ilvl:
        sys.exit("not a Ctrl+C item text: 'Rarity:' or 'Item Level:' is missing")
    head = text.split("--------")[0]
    hits = [(len(n), b) for b in bases.values() for n in b["bases"] if re.search(r"\b" + re.escape(n) + r"\b", head)]
    if not hits:
        sys.exit("unknown base type")
    base = max(hits, key=lambda h: h[0])[1]
    mine = [m for m in mods if m["id"].startswith(base["id"] + "/")]
    order = {"normal": 0, "essence": 1, "perfect_essence": 2, "desecrated": 3}
    found, unknown, side = [], [], None
    for line in text.split("--------", 1)[1].splitlines():
        line = line.strip()
        tag = re.match(r"\{.*?(Prefix|Suffix)", line)
        if line.startswith("{"):
            side = tag.group(1).lower() if tag else ("implicit" if "Implicit" in line else None)
            continue
        if not re.search(r"\d", line) or re.match(r"(Item Level|Requires|Level|Quality|Sockets|Str|Dex|Int)\b", line):
            continue
        if side == "implicit" or re.search(r"\((implicit|rune|enchant)\)", line):
            side = None
            continue
        clean = re.sub(r"\([^)]*\)", "", line).strip()
        c = sorted((m for m in mine if norm(m["text"]) == norm(clean) and side in (None, m["type"])),
                   key=lambda m: order[m["source"]])
        if not c:
            # property lines such as "Armour: 120 (augmented)" are not modifiers
            if ":" not in line:
                unknown.append(line)
            side = None
            continue
        m = c[0]
        # every number must fit: tiers of "Adds # to #" overlap on the first one alone
        v = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", clean)]
        t = [i for i, t in enumerate(m["tiers"]) if t["ranges"]
             and all(min(map(abs, r)) <= x <= max(map(abs, r)) for x, r in zip(v, t["ranges"]))]
        found.append({"text": clean, "mod": m, "tier": len(m["tiers"]) - t[-1] if t else None,
                      "unsure": side is None and len({x["type"] for x in c}) > 1})
        side = None
    return {"base": base, "mods": mods, "rarity": rarity.group(1), "ilvl": int(ilvl.group(1)),
            "found": found, "unknown": unknown}


def slots(it, rarity=None):
    cap = {"Normal": 0, "Magic": 1, "Rare": 3}.get(rarity or it["rarity"])
    if cap is None:
        sys.exit(f"{it['rarity']} items are not crafted here")
    n = lambda s: sum(f["mod"]["type"] == s for f in it["found"])
    return cap - n("prefix"), cap - n("suffix")


def show(it):
    p, s = slots(it)
    print(f"{it['base']['id']}  {it['rarity']}  ilvl {it['ilvl']}  free: {p} prefix, {s} suffix")
    for f in it["found"]:
        m = f["mod"]
        print(f"  {m['type']:6} T{f['tier'] or '?'}/{len(m['tiers'])}  {f['text']}  [{m['family']}]"
              + ("  prefix or suffix? ask for Ctrl+Alt+C text" if f["unsure"] else ""))
    for u in it["unknown"]:
        print("  UNKNOWN, counts as no slot, check by hand:", u)


def odds(it, floor, side, add, want, magic):
    """One random modifier. `magic`: the item becomes rare first (Regal)."""
    rare = "Rare" if magic or it["rarity"] == "Rare" or add else it["rarity"]
    free = dict(zip(("prefix", "suffix"), slots(it, rare)))
    taken = {x for f in it["found"] for x in (f["mod"].get("families") or [f["mod"]["family"]])}
    by = {m["id"]: m for m in it["mods"]}
    normal = it["base"]["pools"]["normal"]
    known = {by[i]["family"]: by[i]["type"] for k in normal for i in normal[k]}
    for a in add + want:
        if a not in known:
            sys.exit(f"unknown family {a}; one of: {', '.join(sorted(known))}")
    for a in add:
        if a in taken:
            sys.exit(f"{a} is already on the item")
        free[known[a]] -= 1
        taken.add(a)
    if min(free.values()) < 0:
        sys.exit("no room for the added modifier")
    if floor > it["ilvl"]:
        sys.exit("item level is below this orb's minimum modifier level")
    rows = []
    for kind in ("prefixes", "suffixes"):
        t = kind[:6]
        if free[t] <= 0 or (side and not t.startswith(side)):
            continue
        for i in normal[kind]:
            m = by[i]
            if taken & set(m.get("families") or [m["family"]]):
                continue
            ok = [x for x in m["tiers"] if x["ilvl"] <= it["ilvl"] and x["weight"] > 0]
            if not ok:
                continue
            ts = [x for x in ok if x["ilvl"] >= floor] or [max(ok, key=lambda x: x["ilvl"])]
            rows.append((sum(x["weight"] for x in ts), t, m, ts))
    total = sum(r[0] for r in rows)
    if not total:
        sys.exit("nothing can be added")
    for w, t, m, ts in sorted(rows, key=lambda r: -r[0]):
        r = lambda x: "/".join(str(a[k]) for a, k in zip(x["ranges"], (0, 0, 0)))
        hi = "/".join(str(a[1]) for a in ts[-1]["ranges"])
        guess = "  ~weight estimated" if any("weightSource" in x for x in ts) else ""
        print(f"{'*' if m['family'] in want else ' '}{100*w/total:5.1f}%  {t:6} {m['text'].splitlines()[0]}  "
              f"({r(ts[0])} to {hi})  [{m['family']}]{guess}")
    if want:
        print(f"WANTED: {100*sum(w for w, _, m, _ in rows if m['family'] in want)/total:.1f}%")


# ---------- money ----------
def ledger():
    return json.load(open(LEDGER)) if os.path.exists(LEDGER) else {"capital": None, "entries": []}


def save(d):
    with open(LEDGER, "w", encoding="utf-8") as h:
        json.dump(d, h, ensure_ascii=False, indent=1)


def stage(c):
    return next(s for s in STAGES if c < s[0])


def decide(now, cost, outcomes):
    out = [tuple(map(float, o.split(":"))) for o in outcomes]
    p = sum(o[0] for o in out)
    if abs(p - 1) > .001 or any(o[0] < 0 for o in out):
        sys.exit(f"outcome probabilities (0-1) must sum to 1, got {p:g}")
    if cost <= 0 or now < 0:
        sys.exit("cost must be above 0 and now at least 0")
    cap = ledger()["capital"]
    if cap is None:
        sys.exit("set the bankroll first: poe2.py capital N")
    ev, need = sum(a * b for a, b in out), (now + cost) * (1 + MIN_PROFIT)
    limit = cap * stage(cap)[2]
    lose = sum(a for a, b in out if b < now + cost)
    print(f"sell now {now:g} | craft cost {cost:g} | expected sale {ev:.1f} | needed {need:.1f}")
    print(f"expected gain over selling now {ev-now-cost:+.1f} ex | chance to end worse {100*lose:.0f}%")
    if cost > limit:
        print(f"SELL: cost is over the {limit:.1f} ex limit for one craft (bankroll {cap:g})")
    else:
        print("CRAFT" if ev >= need else "SELL: profit is below 30%")


def status():
    d = ledger()
    if d["capital"] is None:
        sys.exit("no bankroll yet: poe2.py capital N")
    s = stage(d["capital"])
    t = {k: sum(e["ex"] for e in d["entries"] if e["type"] == k) for k in ("craft", "buy", "sell")}
    print(f"bankroll {d['capital']:g} ex | stage {s[1]} | max per craft {d['capital']*s[2]:.1f} ex")
    print(f"sold {t['sell']:g} | crafts {t['craft']:g} | bought {t['buy']:g} | result {t['sell']-t['craft']-t['buy']:+g} ex")
    for e in d["entries"][-10:]:
        print(f"  {e['date']} {e['type']:5} {e['ex']:g} ex  {e['note']}")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="c", required=True)
    s.add_parser("prices").add_argument("regex")
    s.add_parser("item").add_argument("src")
    o = s.add_parser("odds")
    o.add_argument("src")
    o.add_argument("--floor", type=int, default=0)
    o.add_argument("--side", choices=["p", "s"])
    o.add_argument("--add", default="", help="families already added by an essence")
    o.add_argument("--want", default="")
    o.add_argument("--magic", action="store_true", help="Regal on a magic item")
    d = s.add_parser("decide")
    d.add_argument("--now", type=float, required=True)
    d.add_argument("--cost", type=float, required=True)
    d.add_argument("--outcome", action="append", required=True)
    s.add_parser("capital").add_argument("ex", type=float)
    l = s.add_parser("log")
    l.add_argument("type", choices=["craft", "buy", "sell"])
    l.add_argument("ex", type=float)
    l.add_argument("note")
    s.add_parser("status")
    x = a.parse_args()
    split = lambda v: [i for i in v.split(",") if i]
    if x.c == "prices":
        prices(x.regex)
    elif x.c == "item":
        show(read_item(x.src))
    elif x.c == "odds":
        odds(read_item(x.src), x.floor, x.side, split(x.add), split(x.want), x.magic)
    elif x.c == "decide":
        decide(x.now, x.cost, x.outcome)
    elif x.c == "status":
        status()
    else:
        d = ledger()
        if x.ex < 0:
            sys.exit("amount must not be negative")
        if x.c == "capital":
            d["capital"] = x.ex
        else:
            if d["capital"] is None:
                sys.exit("set the bankroll first: poe2.py capital N")
            d["capital"] = round(d["capital"] + (x.ex if x.type == "sell" else -x.ex), 2)
            d["entries"].append({"date": datetime.date.today().isoformat(), "type": x.type, "ex": x.ex, "note": x.note})
        save(d)
        status()


if __name__ == "__main__":
    main()
