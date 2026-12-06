import json, os, re, sys
M = dict(zip("happy sad tired anxious angry excited lonely bored".split(), "yay sorry rest breathe vent woohoo beside game".split()))
W = re.compile(r"[^\W_]+")
def words(s): return W.findall(s)
def names(s): return [w for w in words(s) if w != "I" and w[0].isupper()]


def solve(c):
    n, m, h, g = c["name"], c["mood"], c["history"], c["message"]
    u = [x[6:] for x in h if x.startswith("user: ")]
    p = [x[11:] for x in h if x.startswith("companion: ")]
    w = {x.lower() for x in words(g) if len(x) >= 3}
    r = []
    for x in u:
        if any(len(y) >= 3 and y.lower() in w for y in words(x)):
            for z in names(x):
                if z not in r: r.append(z)
    s = "Oh %s, %s!" % (n, M[m])
    if r: s += " I remember " + (", ".join(r[:-1]) + " and " + r[-1] if len(r) > 1 else r[0]) + "."
    if p:
        l = [x.lower() for x in words(p[-1])]
        while [x.lower() for x in words(s)] == l: s += " again"
    e = []
    for x in names(g):
        if x not in e: e.append(x)
    return {"reply": s, "remember": e}


def main():
    if os.path.isdir("/input"):
        f = sorted(x for x in os.listdir("/input") if x.endswith(".in"))
        if f:
            os.makedirs("/output", exist_ok=True)
            for x in f:
                with open("/input/" + x, encoding="utf-8") as d: c = json.load(d)
                with open("/output/" + x[:-3] + ".out", "w", encoding="utf-8") as d: d.write(json.dumps(solve(c), ensure_ascii=False) + "\n")
            return
    sys.stdout.write(json.dumps(solve(json.load(sys.stdin)), ensure_ascii=False) + "\n")
main()
