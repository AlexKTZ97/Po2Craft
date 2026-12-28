#!/usr/bin/env python3
"""Κέρδος = (πιθανότητα x τιμή πώλησης) + αξία αποτυχιών - βάση - υλικά, ανά βάση που αγοράζεις.

  python3 profit.py --chance 8.6 --base 2 --materials 0.7 --sell 60 [--fail 0]
Όλα σε Exalted. --chance σε %, --materials ανά βάση, --fail η μέση αξία μιας αποτυχίας.
"""
import argparse, math

NEED = 0.30
a = argparse.ArgumentParser()
for name, needed in (("chance", True), ("base", True), ("materials", True), ("sell", False), ("fail", False)):
    a.add_argument("--" + name, type=float, required=needed, default=0.0)
x = a.parse_args()
p = x.chance / 100
if not 0 < p <= 1 or min(x.base, x.materials, x.sell, x.fail) < 0 or x.base + x.materials == 0:
    a.error("η πιθανότητα θέλει 0-100, τα ποσά όχι αρνητικά, το κόστος πάνω από 0")
cost, back = x.base + x.materials, (1 - p) * x.fail
print(f"κόστος ανά βάση: {cost:.1f} ex | κόστος ανά έτοιμο item: {cost / p:.1f} ex | βάσεις ανά έτοιμο: {1 / p:.1f}")
print(f"ελάχιστη τιμή πώλησης για +{NEED:.0%}: {max(0, ((1 + NEED) * cost - back) / p):.1f} ex")
if p < 1:
    n = math.ceil(math.log(0.1) / math.log(1 - p))
    print(f"για 9 στις 10 φορές ένα έτοιμο: έως {n} βάσεις, {n * cost:.0f} ex")
if x.sell:
    profit = p * x.sell + back - cost
    print(f"αναμενόμενο κέρδος: {profit:+.2f} ex ανά βάση, {profit / p:+.1f} ex ανά έτοιμο ({profit / cost:+.0%})")
    limit = (p * x.sell + back) / (1 + NEED) - x.materials
    print(f"αγόραζε βάση έως: {limit:.1f} ex" if limit > 0 else "καμία τιμή βάσης δεν βγάζει το όριο")
    print("ΑΠΟΦΑΣΗ: " + ("βγαίνει" if profit / cost >= NEED else "ΔΕΝ βγαίνει"))
