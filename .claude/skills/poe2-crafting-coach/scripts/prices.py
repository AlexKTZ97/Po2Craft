#!/usr/bin/env python3
"""Φρέσκες τιμές υλικών από το poe.ninja, σε Exalted.

  python3 prices.py                     οι ισοτιμίες
  python3 prices.py "greater essence of the body" "omen of light"
"""
import json, sys, urllib.parse, urllib.request
from datetime import datetime, timezone

LEAGUE = "Conquerors of Wraeclast"
TYPES = ["Currency", "Essences", "Ritual", "Abyss", "Breach", "Delirium", "Runes", "Forgemarks", "Verisium", "Expedition"]
URL = "https://poe.ninja/poe2/api/economy/exchange/current/overview?league={}&type={}"


def fetch(kind):
    req = urllib.request.Request(URL.format(urllib.parse.quote(LEAGUE), kind), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.load(r)


def main(words):
    first = fetch("Currency")
    rates = first["core"]["rates"]
    if first["core"]["primary"] != "divine" or not first["lines"]:
        sys.exit("Το poe.ninja άλλαξε μορφή ή δεν έχει τιμές για το league. Μη χρησιμοποιήσεις παλιές.")
    ex = rates["exalted"]
    print(f"{LEAGUE}, {datetime.now(timezone.utc):%d/%m/%Y %H:%M} UTC")
    print(f"1 Divine = {ex:.0f} ex = {rates['chaos']:.1f} Chaos | 1 Chaos = {ex / rates['chaos']:.1f} ex")
    if not words:
        return
    rows = []
    for kind in TYPES:
        d = first if kind == "Currency" else fetch(kind)
        names = {i["id"]: i["name"] for i in d["items"] + d["core"]["items"]}
        for l in d["lines"]:
            if l.get("primaryValue"):
                rows.append((names.get(l["id"], l["id"]), l["primaryValue"], l.get("volumePrimaryValue") or 0))
    for w in words:
        hits = [r for r in rows if w.lower() in r[0].lower()]
        if not hits:
            print(f"{w}: ΔΕΝ ΕΧΕΙ ΤΙΜΗ στο poe.ninja")
        for name, value, volume in sorted(hits):
            units = volume / value
            print(f"{name}: {value * ex:.2f} ex, περίπου {units:,.0f} τεμάχια ανταλλαγής" + ("  ΛΙΓΑ, αβέβαιη τιμή" if units < 50 else ""))


main(sys.argv[1:])
