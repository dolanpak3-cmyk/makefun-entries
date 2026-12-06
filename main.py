import json, os, re
from unicodedata import category
W = re.compile(r'[^\W_]+')
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe', 'angry': 'vent', 'excited': 'thrilling', 'lonely': 'company', 'bored': 'game'}
def words(s):
    return W.findall(s)
def names(s):
    return [w for w in words(s) if w != 'I' and category(w[0]) == 'Lu']
def main():
    i = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    o = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    f = os.listdir(i)[0]
    c = json.load(open(os.path.join(i, f), encoding='utf-8'))
    name, mood, hist, msg = c['name'], c['mood'], c['history'], c['message']
    mw = {w.lower() for w in words(msg) if len(w) >= 3}
    up = []
    last = None
    for h in hist:
        if h.startswith('user: '):
            t = h[6:]
            if any(len(w) >= 3 and w.lower() in mw for w in words(t)):
                up.append(t)
        elif h.startswith('companion: '):
            last = h[11:]
    rec = list(dict.fromkeys(n for t in up for n in names(t)))
    r = f"{name}, {M[mood]}! I am here with you."
    if rec:
        r += ' I remember ' + ', '.join(rec) + '.'
    if len(r) > 400:
        r = f"{name}, {M[mood]}! " + ' '.join(rec) + '.'
    if last is not None and [w.lower() for w in words(last)] == [w.lower() for w in words(r)]:
        r += ' tell me more.'
    mn = list(dict.fromkeys(names(msg)))
    rem = ['met ' + ' '.join(mn[k:k + 5]) for k in range(0, len(mn), 5)]
    os.makedirs(o, exist_ok=True)
    with open(os.path.join(o, f[:-3] + '.out'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps({'reply': r, 'remember': rem}) + '\n')
main()
