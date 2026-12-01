import re, glob, os
for f in sorted(glob.glob('work/source-text/*.txt')):
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'^===== PAGE.*$', '', t, flags=re.M)
    lines = [l for l in t.splitlines() if l.strip()]
    drop = ('Teoretick', 'Ing. ', 'Rychl')
    lines = [l for l in lines if not any(d in l for d in drop)]
    words = re.findall(r'[A-Za-z0-9]+', ' '.join(lines))
    print(f"{os.path.basename(f):65s} {len(words):5d}")
