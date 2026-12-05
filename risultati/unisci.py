"""Mette insieme le due metà (impara 2023+2025, verifica 2024+2026) dei risultati per modello di analisi_novita.py.
Uso: python3 unisci.py <cartella con ris_impara_<m>.md e ris_verifica_<m>.md>"""
import re, sys, glob, os
D = sys.argv[1]
ROW = re.compile(r"^\| (\w+) \| ([^|]+?) \| (\d+)( \(non si sa[^)]*\))? \| (\d+) \| (\d+) % \[(-?\d+); (-?\d+)\] \| (\d+|nan) % \| ([+-]?\d+|nan) \[([+-]?\d+|nan); ([+-]?\d+|nan)\] \| ([\d.]+|nan) \|")
HOLE = re.compile(r"^\| (\w+) \| (cala|entra) \| (\d+)( \(non si sa\))? \| (\d+) % \| ([^|]+) \|")


def parse(f):
    out = {}; holes = {}; truth = None; kind = None
    for l in open(f):
        if l.startswith("## Vero:"):
            truth = l.split(":")[1].split()[0].lower()
        elif l.startswith("**per famiglie"):
            kind = "fam"
        elif l.startswith("**a quattro"):
            kind = "q"
        m = ROW.match(l)
        if m:
            g = m.groups()
            out[(truth, kind, g[0], g[1].strip())] = dict(n=int(g[2]), weeks=int(g[4]), p=int(g[5]), lo=int(g[6]), hi=int(g[7]),
                pc=g[8], d=g[9], dlo=g[10], dhi=g[11], a=g[12])
        h = HOLE.match(l)
        if h:
            g = h.groups(); holes[(truth, g[0], g[1])] = dict(n=int(g[2]), side=int(g[4]), dur=g[5].strip())
    return out, holes


R = {}; H = {}
for half in ("impara", "verifica"):
    R[half] = {}; H[half] = {}
    for f in glob.glob(os.path.join(D, f"ris_{half}_*.md")):
        o, h = parse(f); R[half].update(o); H[half].update(h)
print("| vero | analisi | modello | categoria | casi (impara / verifica) | p impara [95 %] | p verifica | controllo (i / v) | differenza impara [95 %] | differenza verifica [95 %] | a (i / v) | regge? |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for k in sorted(R["impara"]):
    a = R["impara"][k]; b = R["verifica"].get(k)
    if not b:
        continue
    ok = a["lo"] <= b["p"] <= a["hi"] and ((a["p"] - 50) * (b["p"] - 50) > 0)
    fewer = a["n"] < 100 or b["n"] < 100
    print(f"| {k[0]} | {'per famiglie' if k[1] == 'fam' else 'a quattro'} | {k[2]} | {k[3]} | {a['n']} / {b['n']} | {a['p']} % [{a['lo']}; {a['hi']}] | {b['p']} % | "
          f"{a['pc']} / {b['pc']} % | {a['d']} [{a['dlo']}; {a['dhi']}] | {b['d']} [{b['dlo']}; {b['dhi']}] | {a['a']} / {b['a']} | "
          f"{'non si sa' if fewer else ('sì' if ok else 'no')} |")
print()
print("| vero | modello | tipo | casi (i / v) | il vero dalla parte della nuova (i / v) | durata mediana del buco (i / v) |")
print("|---|---|---|---|---|---|")
for k in sorted(H["impara"]):
    a = H["impara"][k]; b = H["verifica"].get(k)
    if b:
        print(f"| {k[0]} | {k[1]} | {k[2]} | {a['n']} / {b['n']} | {a['side']} % / {b['side']} % | {a['dur']} / {b['dur']} |")
