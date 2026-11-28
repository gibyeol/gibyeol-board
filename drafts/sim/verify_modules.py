import json, re
root = "/home/user/gibyeol-board/"
data = json.load(open(root + "data/sim/modules-draft.json", encoding="utf-8"))
TAGS = {"food_market","food_restaurant","cafe_alley","beauty_shopping","fashion_shopping","palace_history","kpop","night_view","nature_walk","han_river","museum_exhibit","performance","experience","rest"}
bad = 0
for m in data:
    assert re.fullmatch(r"[a-z0-9-]+", m["id"]), m["id"]
    assert set(m["tags"]) <= TAGS and 1 <= len(m["tags"]) <= 3, m["id"]
    for f in m["facts"]:
        p, n = f["source_page"].rsplit(":", 1)
        line = open(root + p, encoding="utf-8").read().split("\n")[int(n) - 1]
        q = f["quote"]
        if q not in line and q.replace("&", "&amp;") not in line:
            bad += 1; print("MISMATCH", m["id"], f["source_page"], q[:60])
        if f.get("source_url") and f["source_url"] not in open(root + p, encoding="utf-8").read().replace("&amp;", "&"):
            bad += 1; print("URL NOT IN PAGE", m["id"], f["source_url"])
print(len(data), "modules,", sum(len(m["facts"]) for m in data), "facts,", bad, "problems")
