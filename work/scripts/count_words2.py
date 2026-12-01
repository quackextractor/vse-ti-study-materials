import re, glob, os

def clean(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'^===== PAGE.*$', '', t, flags=re.M)
    lines = [l for l in t.splitlines() if l.strip()]
    drop = ('Teoretick', 'Ing. ', 'Rychl')
    lines = [l for l in lines if not any(d in l for d in drop)]
    return ' '.join(lines)

for f in sorted(glob.glob('work/source-text/*PRE_READ*.txt')) + sorted(glob.glob('work/source-text/3a_vyrokova_logika.txt')) + sorted(glob.glob('work/source-text/3b_stromy_1.txt')):
    t = clean(f)
    print(f"{os.path.basename(f):60s} whitespace={len(t.split()):5d} tokens={len(re.findall(r'[A-Za-z0-9]+', t)):5d}")
print('--- AVL/rotation mentions in 3b ---')
for f in glob.glob('work/source-text/3b*'):
    t = open(f, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'(?i)(avl|rotac|vyvaz|vyvá|balance)', t):
        s = max(0, m.start()-80); e = min(len(t), m.end()+80)
        print(os.path.basename(f), '::', ' '.join(t[s:e].split()))
