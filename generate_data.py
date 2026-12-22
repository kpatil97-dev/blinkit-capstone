import csv
import os
import random

rng = random.Random(5050)
os.makedirs("data", exist_ok=True)

STATES = ["Uttar Pradesh", "Madhya Pradesh", "Rajasthan", "Gujarat", "Maharashtra", "Karnataka",
          "Tamil Nadu", "Kerala", "Punjab", "Bihar", "Odisha", "West Bengal"]
STATE_DIGITAL = {"Kerala": 18, "Tamil Nadu": 10, "Karnataka": 9, "Maharashtra": 8, "Gujarat": 7, "Punjab": 8,
                 "West Bengal": 2, "Rajasthan": 0, "Madhya Pradesh": -2, "Odisha": -3, "Uttar Pradesh": -4,
                 "Bihar": -7}
prefix = ["Ram", "Shiv", "Gan", "Kri", "Nar", "Ved", "Man", "Sur", "Lak", "Dev", "Bha", "Jai", "Har", "Mah", "Sat"]
suffix = ["pur", "garh", "nagar", "abad", "ganj", "ur", "wada", "pally", "kot", "ora"]

demo, econ = [], []
did = 1001
used = set()
for state in STATES:
    n = 20
    for k in range(n):
        while True:
            name = rng.choice(prefix) + rng.choice(suffix)
            if (state, name) not in used:
                used.add((state, name)); break
        tier = "Tier-1" if k == 0 else ("Tier-2" if k <= 9 else "Tier-3")
        pop11 = int(rng.lognormvariate(14.0, 0.45)) if tier != "Tier-1" else int(rng.lognormvariate(15.4, 0.3))
        growth = rng.gauss(11.5, 5.0) if tier == "Tier-2" else rng.gauss(9.0, 5.0)
        pop21 = int(pop11 * (1 + growth / 100.0))
        literacy = round(min(97.0, max(48.0, rng.gauss(74.0 + (6 if state in ("Kerala", "Tamil Nadu") else 0), 7.0))), 1)
        urban = round(min(95.0, max(12.0, rng.gauss(38.0, 14.0))), 1)
        internet = round(min(90.0, max(8.0, 22.0 + 0.45 * (literacy - 74.0) + STATE_DIGITAL[state] + rng.gauss(0, 9.0))), 1)
        income = int(max(35000, 38000 + 1700 * internet + rng.gauss(0, 14000)))
        smart = round(min(95.0, max(5.0, internet * 0.9 + rng.gauss(0, 4.0))), 1)
        demo.append([did, state, name, tier, pop11, pop21, literacy, urban])
        econ.append([did, income, internet, smart])
        did += 1

# ---- plant the defects ----
state_variants = {"Madhya Pradesh": ["M.P.", "madhya pradesh"], "Uttar Pradesh": ["U.P.", "uttar pradesh "],
                  "Tamil Nadu": ["tamil nadu", "TamilNadu"], "West Bengal": ["W. Bengal", "west bengal"],
                  "Rajasthan": ["rajasthan"]}
for r in demo:
    if r[1] in state_variants and rng.random() < 0.18:
        r[1] = rng.choice(state_variants[r[1]])
    if rng.random() < 0.015:
        r[6] = round(r[6] + 100, 1) if rng.random() < 0.5 else r[6]     # literacy typed with a stray leading 1
    if rng.random() < 0.012:
        r[5] = 0                                                        # 2021 population missing, typed as 0
for r in econ:
    if rng.random() < 0.07:
        r[2] = ""                                                       # internet share not reported
    if rng.random() < 0.05:
        r[3] = ""
# a few districts exist in only one file
econ_only = [[9000 + i, rng.randint(60000, 140000), round(rng.uniform(20, 70), 1), round(rng.uniform(20, 70), 1)]
             for i in range(6)]
econ.extend(econ_only)
demo = [r for r in demo if r[0] not in (1030, 1075, 1118, 1160)]        # 4 districts missing from the demographic file
for i in rng.sample(range(len(demo)), 12):
    demo.append(list(demo[i]))
rng.shuffle(demo)
rng.shuffle(econ)

with open("data/demographics_raw.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["district_id", "state", "district", "city_tier", "population_2011", "population_2021",
                "literacy_pct", "urban_pct"])
    w.writerows(demo)
with open("data/digital_economy_raw.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["district_id", "per_capita_income_inr", "internet_users_pct", "smartphone_users_pct"])
    w.writerows(econ)
print("data/demographics_raw.csv:", len(demo), "rows; data/digital_economy_raw.csv:", len(econ), "rows")