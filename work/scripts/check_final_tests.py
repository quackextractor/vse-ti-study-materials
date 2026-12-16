# -*- coding: utf-8 -*-
"""Automated checks for the rewritten final tests (4EK153).

Verifies all three final tests (15 all topics, 16A/16B days 1-5 variants) and
their answer keys against the builder data and the rendered PDFs using
PyMuPDF. Recomputes the mathematical answers independently, checks
structure/points/topics, multiple choice, key completeness, independence
wording, geometry/boxes, outputs, baselines, stale references and renders
every page to PNG for visual review.
"""
import hashlib
import heapq
import html
import itertools
import math
import os
import random
import re
import subprocess
import sys
from collections import deque
from pathlib import Path

import pymupdf as fitz
from reportlab.lib.units import mm

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parents[1]
OUT = ROOT / "work" / "out"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import build_final_test as bft15            # noqa: E402
import build_final_test_1_5_a as bft16a     # noqa: E402
import build_final_test_1_5_b as bft16b     # noqa: E402
import build_filled_solutions as bfsol      # noqa: E402
import filled_solution_common as fsc        # noqa: E402

# Filled-solution variants that must exist after each sequential commit:
# A first, then A+B, then A+B+FULL.
EXPECTED_FILLED = ["A", "B", "FULL"]
FILLED_META = {
    "A": {
        "output": "16-finalni-test-dny1-5-A-reseni-vyplneno.pdf",
        "blank": "16-finalni-test-dny1-5-A.pdf",
        "key": "16-finalni-test-dny1-5-A-reseni.pdf",
    },
    "B": {
        "output": "16-finalni-test-dny1-5-B-reseni-vyplneno.pdf",
        "blank": "16-finalni-test-dny1-5-B.pdf",
        "key": "16-finalni-test-dny1-5-B-reseni.pdf",
    },
    "FULL": {
        "output": "15-finalni-test-reseni-vyplneno.pdf",
        "blank": "15-finalni-test.pdf",
        "key": "15-finalni-test-reseni.pdf",
    },
}

BASELINES = {
    "work/out/15-finalni-test.pdf":
        "DCABD1BB43EB3E7DED7DDA7A657E9E2ABB6918CA7B6076EAB6B3E99244B6AA34",
    "work/out/15-finalni-test-reseni.pdf":
        "9D097F6C198ED833E60A1BD9DCB909FCC0AC41EAFBFEC69B61E2613A196C360C",
    "work/scripts/build_final_test.py":
        "E1800F68F04256748E1F3A15A5FD5F1E6ED2816B63F6331EF6E3400690BF7288",
    "work/scripts/final_test_common.py":
        "69B3F3E959076D219CA36F3C9A25B8032558B381F8C867968ECDBADE9004C5AE",
}

# Old unsuffixed days 1-5 names built dynamically so the stale-reference scan
# never matches the checker itself (the checker is excluded from that scan).
OLD_BUILDER = "build_final_test_" + "1_5.py"
OLD_TEST_PDF = "16-finalni-test-dny1-5.pdf"
OLD_KEY_PDF = "16-finalni-test-dny1-5" + "-reseni.pdf"

PAGE_W, PAGE_H = fitz.paper_size("a4")
MARGIN_L = 18 * mm
MARGIN_R = 18 * mm
MARGIN_T = 16 * mm
MARGIN_B = 17 * mm
CONTENT_WIDTH_MM = 169.76

FAILURES = []
NOTES = []


def ok(msg):
    print(f"[OK]   {msg}")


def fail(msg):
    FAILURES.append(msg)
    print(f"[FAIL] {msg}")


def info(msg):
    print(f"[INFO] {msg}")


# ---------------------------------------------------------------- text helpers
DASHES = "\u2013\u2014\u2012\u2010\u2212"


def norm(text):
    """Whitespace, NBSP and dash normalisation for comparisons."""
    text = text.replace("\u00a0", " ").replace("\u202f", " ")
    for d in DASHES:
        text = text.replace(d, "-")
    text = text.replace("\u00ad", "")
    return re.sub(r"\s+", " ", text).strip()


def compact(text):
    return re.sub(r"\s+", "", norm(text))


def plain_html(text):
    """Strip ReportLab paragraph markup/entities, normalise dashes/spaces."""
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    return norm(text)


def cflat(text):
    return compact(text).lower()


def strip_footer_lines(page_text):
    out = []
    for line in page_text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s == "4EK153 – Teoretické základy informatiky":
            continue
        if re.fullmatch(r"strana \d+ / \d+", s):
            continue
        out.append(line)
    return "\n".join(out)


def pdf_text(doc):
    return "\n".join(p.get_text() for p in doc)


def pdf_spans(page):
    spans = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if span["text"].strip():
                    spans.append(span)
    return spans


# ---------------------------------------------------------------- independent math
def ref_chybejici(A):
    s = set(A)
    x = 1
    while x in s:
        x += 1
    return x


def ref_nejvetsi_rozdil(A):
    n = len(A)
    if n < 2:
        return None
    return max(A[j] - A[i] for i in range(n) for j in range(i + 1, n))


def ref_pocet_pari(A, c):
    return sum(1 for i in range(len(A)) for j in range(i + 1, len(A))
               if A[i] + A[j] == c)


def ref_sift_down(A, i):
    A = list(A)
    n = len(A)
    while True:
        l, r = 2 * i + 1, 2 * i + 2
        k = i
        if l < n and A[l] > A[k]:
            k = l
        if r < n and A[r] > A[k]:
            k = r
        if k == i:
            return A
        A[i], A[k] = A[k], A[i]
        i = k


def binary_search_mids(arr, target):
    l, r = 0, len(arr) - 1
    mids, vals = [], []
    while l <= r:
        m = (l + r) // 2
        mids.append(m)
        vals.append(arr[m])
        if arr[m] == target:
            return mids, vals, True
        if arr[m] < target:
            l = m + 1
        else:
            r = m - 1
    return mids, vals, False


def bst_from_values(values):
    root = None
    left, right = {}, {}

    def insert(node, v):
        if node is None:
            return v
        if v < node:
            left[node] = insert(left.get(node), v)
        elif v > node:
            right[node] = insert(right.get(node), v)
        return node

    for v in values:
        root = insert(root, v)

    def height(node):
        if node is None:
            return -1
        return 1 + max(height(left.get(node)), height(right.get(node)))

    def inorder(node):
        if node is None:
            return []
        return inorder(left.get(node)) + [node] + inorder(right.get(node))

    return root, left, right, height(root), inorder(root)


def truth_values(fn):
    vals = []
    for a, b, c in itertools.product((0, 1), repeat=3):
        vals.append(int(bool(fn(a, b, c))))
    return vals


def udnf_literals(rows):
    literal_exprs = []
    for a, b, c in rows:
        e = ""
        e += "x1" if a else "¬x1"
        e += "x2" if b else "¬x2"
        e += "x3" if c else "¬x3"
        literal_exprs.append(e)
    return literal_exprs


def check_graph_struct(vertices, edges, expected_m, expected_min_cost,
                       expected_bfs=None, expected_dfs=None,
                       expected_dist=None, expected_pred=None,
                       start=None, answer_html=None, label="",
                       check_bfs=False, check_dijkstra=False, check_mst=False):
    V = list(vertices)
    vset = set(V)
    if len(vset) != len(V):
        raise AssertionError(f"{label}: duplicate vertices")
    seen = set()
    adj = {v: [] for v in V}
    weight = {}
    for a, b, w in edges:
        if a not in vset or b not in vset:
            raise AssertionError(f"{label}: edge endpoint outside V: {(a, b, w)}")
        if a == b:
            raise AssertionError(f"{label}: self loop {a}")
        key = tuple(sorted((a, b)))
        if key in seen:
            raise AssertionError(f"{label}: duplicate edge {key}")
        seen.add(key)
        if not isinstance(w, int) or w <= 0:
            raise AssertionError(f"{label}: non-positive weight {w}")
        adj[a].append((b, w))
        adj[b].append((a, w))
        weight[key] = w
    if len(edges) != expected_m:
        raise AssertionError(f"{label}: expected {expected_m} edges, got {len(edges)}")
    for v in V:
        adj[v].sort(key=lambda t: t[0])
    # connectivity
    q = deque([V[0]])
    vis = {V[0]}
    while q:
        u = q.popleft()
        for v, _ in adj[u]:
            if v not in vis:
                vis.add(v)
                q.append(v)
    if vis != vset:
        raise AssertionError(f"{label}: graph is not connected")

    def bfs(s):
        q = deque([s])
        seen, order = {s}, []
        while q:
            u = q.popleft()
            order.append(u)
            for v, _ in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        return order

    def dfs(s):
        seen, order = set(), []

        def go(u):
            seen.add(u)
            order.append(u)
            for v, _ in adj[u]:
                if v not in seen:
                    go(v)

        go(s)
        return order

    if start is not None:
        got_bfs, got_dfs = bfs(start), dfs(start)
        if expected_bfs is not None and got_bfs != expected_bfs:
            raise AssertionError(f"{label}: BFS {got_bfs} != {expected_bfs}")
        if expected_dfs is not None and got_dfs != expected_dfs:
            raise AssertionError(f"{label}: DFS {got_dfs} != {expected_dfs}")

    # Dijkstra
    dist = {v: float("inf") for v in V}
    pred = {v: None for v in V}
    if start is not None:
        dist[start] = 0
        pq = [(0, start)]
        done = set()
        while pq:
            d, u = heapq.heappop(pq)
            if u in done:
                continue
            done.add(u)
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    pred[v] = u
                    heapq.heappush(pq, (nd, v))
        if expected_dist is not None:
            got = {v: dist[v] for v in V}
            if got != expected_dist:
                raise AssertionError(f"{label}: Dijkstra {got} != {expected_dist}")
        if expected_pred is not None:
            gotp = {v: pred[v] for v in V if v != start}
            if gotp != expected_pred:
                raise AssertionError(f"{label}: preds {gotp} != {expected_pred}")

    # Kruskal MST
    parent = {v: v for v in V}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    mst_edges, cost = [], 0
    for a, b, w in sorted(edges, key=lambda e: (e[2], e[0], e[1])):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
            mst_edges.append((a, b, w))
            cost += w
    if cost != expected_min_cost:
        raise AssertionError(f"{label}: MST cost {cost} != {expected_min_cost}")

    if answer_html is not None:
        ans = plain_html(answer_html)
        ans_l = ans.lower()
        if check_bfs:
            bstr = ", ".join(expected_bfs)
            dstr = ", ".join(expected_dfs)
            if f"bfs: {bstr}".lower() not in ans_l:
                raise AssertionError(f"{label}: answer missing BFS {bstr}")
            if f"dfs: {dstr}".lower() not in ans_l:
                raise AssertionError(f"{label}: answer missing DFS {dstr}")
        # Dijkstra answer: first distance list before 'Předchůdci'
        if check_dijkstra:
            head = ans.split("Předchůdci")[0]
            pairs = re.findall(r"\b([A-F])\s*=\s*(\d+)", head)
            parsed = {v: int(d) for v, d in pairs}
            computed = {v: dist[v] for v in V}
            if parsed != computed:
                raise AssertionError(f"{label}: parsed key distances {parsed} != {computed}")
            if "Předchůdci" in ans:
                mid = ans.split("Předchůdci", 1)[1].split("(cesty")[0]
                ppairs = re.findall(r"([A-F])\s*←\s*([A-F])", mid)
                parsed_pred = {child: par for child, par in ppairs}
                computed_pred = {v: pred[v] for v in V if v != start}
                if parsed_pred != computed_pred:
                    raise AssertionError(
                        f"{label}: parsed key predecessors {parsed_pred} != {computed_pred}")
                for v, par in computed_pred.items():
                    w = weight[tuple(sorted((v, par)))]
                    if dist[par] + w != dist[v]:
                        raise AssertionError(f"{label}: invalid predecessor edge {par}->{v}")
        if check_mst:
            mst_part = ans.split("Hrany kostry:")[1].split(";")[0] if "Hrany kostry:" in ans else ans
            listed = re.findall(r"([A-F])\s*-\s*([A-F])\s*\((\d+)\)", mst_part)
            if len(listed) != len(mst_edges):
                raise AssertionError(
                    f"{label}: key lists {len(listed)} MST edges, need {len(mst_edges)}")
            parent2 = {v: v for v in V}
            total = 0
            seen2 = set()
            for a, b, w in listed:
                w = int(w)
                key = tuple(sorted((a, b)))
                if key in seen2:
                    raise AssertionError(f"{label}: duplicate MST edge {key}")
                seen2.add(key)
                if key not in weight or weight[key] != w:
                    raise AssertionError(f"{label}: MST edge {(a, b, w)} not in graph")
                ra, rb = find_root(parent2, a), find_root(parent2, b)
                if ra == rb:
                    raise AssertionError(f"{label}: MST edges contain a cycle")
                parent2[ra] = rb
                total += w
            if total != expected_min_cost:
                raise AssertionError(f"{label}: key MST cost {total} != {expected_min_cost}")
            if f"{expected_min_cost}" not in ans:
                raise AssertionError(f"{label}: key missing MST cost {expected_min_cost}")
    return adj, dist, pred, mst_edges, cost


def find_root(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def huffman_cost(freqs):
    heap = [f for _, f in freqs]
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        total += a + b
        heapq.heappush(heap, a + b)
    return total


def prefix_free(codes):
    vals = list(codes)
    for i in range(len(vals)):
        for j in range(len(vals)):
            if i != j and vals[j].startswith(vals[i]):
                return False
    return True


def parse_answer_grammar(text):
    """Extract productions written as 'A → alt | alt, B → ...' from key text."""
    rules = {}
    matches = list(re.finditer(r"(?<![A-Za-z0-9])([A-Z](?:['′’])?)\s*→\s*", text))
    for idx, m in enumerate(matches):
        head = m.group(1).replace("′", "'").replace("’", "'")
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        seg = text[start:end]
        seg = re.split(r"\.\s", seg, maxsplit=1)[0]
        seg = seg.strip().rstrip(",;.")
        for alt in seg.split("|"):
            alt = alt.strip().strip(",;.")
            alt = re.sub(r",\s*$", "", alt).strip()
            if alt in ("ε", "eps", "epsilon"):
                symbols = []
            elif not alt:
                continue
            else:
                symbols = alt.split()
            rules.setdefault(head, []).append(symbols)
    return rules


def grammar_left_recursive(rules):
    for head, alts in rules.items():
        for alt in alts:
            if alt and alt[0] == head:
                return True
    return False


def grammar_strings(rules, start="S", max_len=6, max_states=50000):
    nonterms = set(rules)
    results, seen, stack = set(), set(), [tuple([start])]
    while stack:
        seq = stack.pop()
        if seq in seen:
            continue
        seen.add(seq)
        if len(seen) > max_states:
            raise RuntimeError("grammar derivation state limit exceeded")
        if len(seq) > max_len + 2:
            continue
        nts = [i for i, s in enumerate(seq) if s in nonterms]
        if not nts:
            word = "".join(seq)
            if len(word) <= max_len:
                results.add(word)
            continue
        i = nts[0]
        for alt in rules[seq[i]]:
            new = seq[:i] + tuple(alt) + seq[i + 1:]
            if len(new) <= max_len + 2:
                stack.append(new)
    return results


def aho_matches(patterns, text):
    """Independent Aho-Corasick: returns matches sorted by ending position."""
    nxt = [{}]
    fail = [0]
    out = [[]]

    def new_node():
        nxt.append({})
        fail.append(0)
        out.append([])
        return len(nxt) - 1

    for p in patterns:
        node = 0
        for ch in p:
            if ch not in nxt[node]:
                nxt[node][ch] = new_node()
            node = nxt[node][ch]
        out[node].append(p)
    q = deque()
    for ch, child in nxt[0].items():
        fail[child] = 0
        q.append(child)
    while q:
        u = q.popleft()
        for ch, v in nxt[u].items():
            q.append(v)
            f = fail[u]
            while f and ch not in nxt[f]:
                f = fail[f]
            fail[v] = nxt[f].get(ch, 0) if not (f == 0 and ch not in nxt[0]) else 0
            if fail[v] == v:
                fail[v] = 0
            out[v] = out[v] + out[fail[v]]
    node = 0
    matches = []
    for i, ch in enumerate(text):
        while node and ch not in nxt[node]:
            node = fail[node]
        node = nxt[node].get(ch, 0)
        for p in out[node]:
            matches.append((i, p))
    matches.sort(key=lambda t: (t[0], patterns.index(t[1])))
    return matches, fail, nxt, out


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


# ---------------------------------------------------------------- checks
def sha256_of(path):
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def check_baselines(stage):
    good = True
    for rel, expected in BASELINES.items():
        path = ROOT / rel
        if not path.exists():
            fail(f"baseline file missing ({stage}): {rel}")
            good = False
            continue
        got = sha256_of(path)
        if got != expected:
            fail(f"BASELINE CHANGED ({stage}): {rel} sha256 {got} != {expected}")
            good = False
            print(f"[FAIL] BASELINE CHANGED ({stage}): {rel}\n"
                  f"       expected {expected}\n       got      {got}")
        else:
            ok(f"baseline unchanged ({stage}): {rel}")
    return good


def check_stale_references():
    # Exact old paths must be absent (never glob, which would match A/B files).
    old_paths = [
        OUT / OLD_TEST_PDF,
        OUT / OLD_KEY_PDF,
        SCRIPTS / OLD_BUILDER,
    ]
    for p in old_paths:
        if p.exists():
            fail(f"stale old output/script still exists: {p}")
        else:
            ok(f"stale old path absent: {p.relative_to(ROOT)}")
    # Scan README, all builders and other scripts; exclude this checker's own
    # dynamic absence assertions.
    scan_files = [ROOT / "README.md"]
    for p in sorted(SCRIPTS.glob("*.py")):
        if p.resolve() == Path(__file__).resolve():
            continue
        scan_files.append(p)
    needles = [OLD_BUILDER, OLD_TEST_PDF, OLD_KEY_PDF]
    for f in scan_files:
        if not f.exists():
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        for needle in needles:
            if needle in text:
                fail(f"stale unsuffixed days 1-5 reference '{needle}' in {f.relative_to(ROOT)}")
    ok(f"stale-reference scan clean over {len(scan_files)} files")
    # README local links resolve.
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    links = re.findall(r"\]\(([^)]+)\)", readme)
    bad = 0
    for link in links:
        if link.startswith(("http://", "https://", "#")):
            continue
        target = (ROOT / link).resolve()
        if not target.exists():
            fail(f"README link does not resolve: {link}")
            bad += 1
    reqs = ["16-finalni-test-dny1-5-A.pdf", "16-finalni-test-dny1-5-A-reseni.pdf",
            "16-finalni-test-dny1-5-B.pdf", "16-finalni-test-dny1-5-B-reseni.pdf",
            "build_final_test_1_5_a.py", "build_final_test_1_5_b.py",
            "build_filled_solutions.py", "docs/qa-notes-filled-solutions.md"]
    for key in EXPECTED_FILLED:
        reqs.append(FILLED_META[key]["output"])
    for req in reqs:
        if req not in readme:
            fail(f"README missing reference to {req}")
    if bad == 0:
        ok(f"README local links resolve ({len(links)} links) and mention A/B outputs/builders")


def check_mock_untouched():
    mock_files = [SCRIPTS / "build_test.py", OUT / "10-zkusebni-test.pdf",
                  OUT / "10-zkusebni-test-reseni.pdf"]
    for f in mock_files:
        if not f.exists():
            fail(f"mock file missing: {f}")
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "--",
             "work/scripts/build_test.py", "work/out/10-zkusebni-test.pdf",
             "work/out/10-zkusebni-test-reseni.pdf"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            if proc.stdout.strip():
                fail(f"mock files modified: {proc.stdout.strip()}")
            else:
                ok("mock build_test.py and mock PDFs unchanged (git clean)")
        else:
            info("git status unavailable for mock files; existence checked only")
    except Exception as exc:
        info(f"git status unavailable for mock files ({exc}); existence checked only")
    preserved = [
        "work/scripts/build_final_test_1_5_a.py", "work/scripts/build_final_test_1_5_b.py",
        "work/out/16-finalni-test-dny1-5-A.pdf", "work/out/16-finalni-test-dny1-5-A-reseni.pdf",
        "work/out/16-finalni-test-dny1-5-B.pdf", "work/out/16-finalni-test-dny1-5-B-reseni.pdf",
    ]
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "--"] + preserved,
            cwd=str(ROOT), capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            if proc.stdout.strip():
                fail(f"protected blank/key files modified: {proc.stdout.strip()}")
            else:
                ok("protected blank/key PDFs and builders unchanged (git clean)")
        else:
            info("git status unavailable for protected blank/key files; existence checked only")
    except Exception as exc:
        info(f"git status unavailable for protected blank/key files ({exc})")


def run_builders():
    scripts = [
        SCRIPTS / "build_final_test.py",
        SCRIPTS / "build_final_test_1_5_a.py",
        SCRIPTS / "build_final_test_1_5_b.py",
        SCRIPTS / "filled_solution_common.py",
        SCRIPTS / "build_filled_solutions.py",
        SCRIPTS / "check_final_tests.py",
    ]
    for s in scripts:
        if not s.exists():
            fail(f"missing build script {s}")
            continue
        try:
            compile(s.read_text(encoding="utf-8"), str(s), "exec")
        except SyntaxError as exc:
            fail(f"syntax error in {s}: {exc}")
            continue
        ok(f"script exists and compiles: {s.name}")
    for name, mod in (("build_final_test.py", bft15),
                      ("build_final_test_1_5_a.py", bft16a),
                      ("build_final_test_1_5_b.py", bft16b)):
        if not callable(getattr(mod, "build_all", None)):
            fail(f"{name} does not expose callable build_all")
    env = dict(os.environ, PYTHONIOENCODING="utf-8")

    def pdf_semantic(blob):
        doc = fitz.open(stream=blob, filetype="pdf")
        h = hashlib.sha256()
        meta = doc.metadata or {}
        for k in ("title", "author", "subject"):
            h.update(str(meta.get(k, "")).encode("utf-8"))
        h.update(str(doc.page_count).encode())
        for page in doc:
            pm = page.get_pixmap(dpi=30)
            h.update(pm.samples)
        doc.close()
        return h.hexdigest()

    protected_rel = [
        "work/out/16-finalni-test-dny1-5-A.pdf", "work/out/16-finalni-test-dny1-5-A-reseni.pdf",
        "work/out/16-finalni-test-dny1-5-B.pdf", "work/out/16-finalni-test-dny1-5-B-reseni.pdf",
    ]
    saved = {rel: (ROOT / rel).read_bytes() for rel in protected_rel if (ROOT / rel).exists()}
    before_sem = {rel: pdf_semantic(blob) for rel, blob in saved.items()}
    # Only variant A/B builders are executed; the comprehensive 15 test must
    # stay byte-identical, so build_final_test.py is never run in place.
    for name in ("build_final_test_1_5_a.py", "build_final_test_1_5_b.py"):
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS / name)], cwd=str(ROOT), env=env,
            capture_output=True, text=True, encoding="utf-8", timeout=120)
        if proc.returncode != 0:
            fail(f"build entry point failed: {name}: {proc.stdout} {proc.stderr}")
        else:
            ok(f"build entry point runs: {name}")
    # Builders rewrite PDFs with a fresh creation timestamp; verify the
    # protected blank/key content is semantically unchanged, then restore
    # the committed bytes so the working tree stays clean.
    for rel, blob in saved.items():
        after = pdf_semantic((ROOT / rel).read_bytes())
        if after != before_sem[rel]:
            fail(f"protected blank/key content changed by rebuild: {rel}")
        (ROOT / rel).write_bytes(blob)
    if saved:
        ok(f"protected blank/key PDFs semantically unchanged after rebuild; "
           f"restored {len(saved)} original files")
    for key, cfg in bfsol.VARIANTS.items():
        try:
            bfsol.validate_variant(cfg)
            ok(f"filled variant config valid: {key}")
        except Exception as exc:
            fail(f"filled variant config invalid: {key}: {exc}")
    for key in EXPECTED_FILLED:
        out_path = OUT / FILLED_META[key]["output"]
        saved_out = out_path.read_bytes() if out_path.exists() else None
        before_out_sem = pdf_semantic(saved_out) if saved_out is not None else None
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS / "build_filled_solutions.py"), key],
            cwd=str(ROOT), env=env, capture_output=True, text=True,
            encoding="utf-8", timeout=120)
        if proc.returncode != 0:
            fail(f"filled build failed: {key}: {proc.stdout} {proc.stderr}")
        else:
            last = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else "ok"
            ok(f"filled build entry point runs: {key} ({last})")
            if saved_out is not None:
                after_sem = pdf_semantic(out_path.read_bytes())
                if after_sem != before_out_sem:
                    fail(f"filled output content changed on rebuild: {key}")
                # Preserve committed/working bytes despite fresh PDF timestamp.
                out_path.write_bytes(saved_out)
                ok(f"filled output semantically stable on rebuild; restored bytes: {key}")
    info("build_final_test.py not executed in place (15 PDFs validated as-is)")


def check_outputs():
    files = [
        OUT / "15-finalni-test.pdf",
        OUT / "15-finalni-test-reseni.pdf",
        OUT / "16-finalni-test-dny1-5-A.pdf",
        OUT / "16-finalni-test-dny1-5-A-reseni.pdf",
        OUT / "16-finalni-test-dny1-5-B.pdf",
        OUT / "16-finalni-test-dny1-5-B-reseni.pdf",
    ] + [OUT / FILLED_META[key]["output"] for key in EXPECTED_FILLED]
    for f in files:
        if not f.exists():
            fail(f"missing output PDF {f}")
        elif f.stat().st_size <= 20 * 1024:
            fail(f"output PDF too small ({f.stat().st_size} B): {f}")
        else:
            try:
                doc = fitz.open(f)
                if doc.page_count < 1:
                    fail(f"PDF has no pages: {f}")
                else:
                    ok(f"output {f.name}: {f.stat().st_size} B, {doc.page_count} pages")
                doc.close()
            except Exception as exc:
                fail(f"cannot open {f}: {exc}")


def check_structure(test, doc, key_doc):
    label = test["label"]
    module = test["module"]
    TASKS = module.TASKS
    META = module.META
    test_text = pdf_text(doc)
    key_text = pdf_text(key_doc)
    flat = norm(test_text)
    cf = cflat(test_text)
    key_flat = norm(key_text)

    # header and metadata
    required = ["60 minut", "Maximum: 60 bodů", "7 úloh", "Počet úloh: 7",
                "Pomůcky: propiska, kalkulačka (ne mobil)",
                "syntaktické chyby se nepenalizují",
                "slovní popis algoritmu", "částečný počet bodů",
                "postup"]
    for req in required:
        if cflat(req) not in cf:
            fail(f"{label}: header/instructions missing '{req}'")
    variant = test["variant"]
    if variant not in ("15", "16A", "16B"):
        raise ValueError(f"unknown test variant {variant!r}")
    if META["minutes"] != 60 or META["maximum"] != 60 or META["task_count"] != 7:
        fail(f"{label}: META not 60/60/7")
    if len(TASKS) != 7 or sum(t["points"] for t in TASKS) != 60:
        fail(f"{label}: builder tasks/points not 7/60")
    title_expected = test["title_expected"]
    key_title_expected = test["key_title_expected"]
    if norm(META["title"]).lower() != norm(title_expected).lower():
        fail(f"{label}: META title {META['title']!r} != {title_expected!r}")
    if norm(title_expected).lower() not in flat.lower():
        fail(f"{label}: exact visible title '{title_expected}' missing in test PDF")
    elif norm(key_title_expected).lower() not in norm(key_text).lower():
        fail(f"{label}: exact visible key title '{key_title_expected}' missing in key PDF")
    elif "řešení a bodování" in flat.lower():
        fail(f"{label}: test PDF unexpectedly contains key title text 'řešení a bodování'")
    else:
        ok(f"{label}: exact visible test/key titles verified ({title_expected})")
    if variant == "16A":
        if "varianta a" not in flat.lower() or "varianta b" in flat.lower():
            fail(f"{label}: test 16A title/variant mismatch in PDF")
        if "varianta b" in norm(key_text).lower():
            fail(f"{label}: key 16A unexpectedly mentions variant B")
    elif variant == "16B":
        if "varianta b" not in flat.lower() or "varianta a" in flat.lower():
            fail(f"{label}: test 16B title/variant mismatch in PDF")
        if "varianta a" in norm(key_text).lower():
            fail(f"{label}: key 16B unexpectedly mentions variant A")

    # item-level point labels parsed from rendered page text, excluding task heading lines
    item_pts, heading_pts = [], []
    for page in doc:
        body_lines = []
        for line in page.get_text().splitlines():
            st = norm(line)
            mh = re.match(r"^Úloha\s+\d+\s*-\s*.*\((\d+)\s*b\)$", st)
            if mh:
                heading_pts.append(int(mh.group(1)))
                continue
            body_lines.append(line)
        body_text = norm("\n".join(body_lines))
        for m in re.finditer(r"\(\s*(\d+)\s*b\s*\)", body_text):
            item_pts.append(int(m.group(1)))
    expected_pts = [it["points"] for t in TASKS for it in t["items"]]
    if sum(item_pts) != 60:
        fail(f"{label}: parsed rendered item points sum {sum(item_pts)} != 60 ({item_pts})")
    elif sorted(item_pts) != sorted(expected_pts):
        fail(f"{label}: rendered item points {sorted(item_pts)} != builder {sorted(expected_pts)}")
    else:
        ok(f"{label}: parsed {len(item_pts)} rendered item labels, sum {sum(item_pts)} b")
    if sorted(heading_pts) != sorted(t["points"] for t in TASKS):
        fail(f"{label}: rendered task heading points {heading_pts} != blueprint")
    else:
        ok(f"{label}: rendered task headings 7 with sum {sum(heading_pts)} b")

    # topic coverage
    topics = []
    for t in TASKS:
        for it in t["items"]:
            topics.append(it["topic"])
    tset = set(topics)
    if variant == "15":
        expected_topics = {f"{d}{p}" for d in range(1, 7) for p in "ab"}
        if tset != expected_topics:
            fail(f"{label}: topic coverage {sorted(tset)} != {sorted(expected_topics)}")
        else:
            ok(f"{label}: covers all 12 topics 1a..6b")
    else:
        expected_topics = {f"{d}{p}" for d in range(1, 6) for p in "ab"}
        if tset != expected_topics:
            fail(f"{label}: {variant} topic coverage {sorted(tset)} != "
                 f"{sorted(expected_topics)} (only 1a-5b allowed)")
        else:
            ok(f"{label}: {variant} covers exactly days 1-5 topics 1a..5b, no 6a/6b")

    return test_text, key_text, flat, cf, key_flat


def eval_bool_formula(expr, env):
    """Evaluate a small propositional formula with ¬, ∧, ∨, ⇒ and xN vars."""
    toks = re.findall(r"¬|∨|∧|⇒|\(|\)|x[1-9]", norm(expr).replace(" ", ""))
    pos = 0

    def peek():
        return toks[pos] if pos < len(toks) else None

    def take(expected=None):
        nonlocal pos
        tok = peek()
        if tok is None or (expected is not None and tok != expected):
            raise ValueError(f"formula parse error at {pos} in {expr!r}")
        pos += 1
        return tok

    def p_imp():
        left = p_or()
        if peek() == "⇒":
            take("⇒")
            right = p_imp()
            return (not left) or right
        return left

    def p_or():
        val = p_and()
        while peek() == "∨":
            take("∨")
            rhs = p_and()
            val = val or rhs
        return val

    def p_and():
        val = p_not()
        while peek() == "∧":
            take("∧")
            rhs = p_not()
            val = val and rhs
        return val

    def p_not():
        if peek() == "¬":
            take("¬")
            return not p_not()
        if peek() == "(":
            take("(")
            val = p_imp()
            take(")")
            return val
        tok = take()
        if tok not in env:
            raise ValueError(f"unknown variable {tok} in {expr!r}")
        return bool(env[tok])

    res = p_imp()
    if pos != len(toks):
        raise ValueError(f"trailing tokens in {expr!r}")
    return res


def formula_table(expr):
    variables = sorted(set(re.findall(r"x[1-9]", expr)))
    table = []
    for bits in itertools.product((0, 1), repeat=len(variables)):
        env = dict(zip(variables, bits))
        table.append(int(eval_bool_formula(expr, env)))
    return tuple(table)


def check_mc(test, doc, key_doc, key_flat):
    label = test["label"]
    variant = test["variant"]
    TASKS = test["module"].TASKS
    t1 = TASKS[0]
    items = t1["items"]
    if len(items) != 8:
        fail(f"{label}: Task 1 has {len(items)} items, expected 8")
    letters = []
    test_cf = cflat(pdf_text(doc))
    key_cf = cflat(pdf_text(key_doc))
    forbidden = ["všechny", "některé z výše uvedených", "žádná z možností"]
    for it in items:
        lab = it["label"]
        if len(it["options"]) != 4:
            fail(f"{label} T1{lab}: {len(it['options'])} options")
        if it["correct"] not in "ABCD":
            fail(f"{label} T1{lab}: invalid correct letter {it['correct']}")
        letters.append(it["correct"])
        opts_plain = [norm(plain_html(o)) for o in it["options"]]
        q_plain = norm(plain_html(it["question"]))
        if cflat(q_plain) not in test_cf:
            fail(f"{label} T1{lab}: question not rendered in test: {q_plain}")
        if len({cflat(o) for o in opts_plain}) != 4:
            fail(f"{label} T1{lab}: option texts are not distinct")
        for opt in it["options"]:
            low = norm(opt).lower()
            for bad in forbidden:
                if bad in low or cflat(bad) in cflat(opt):
                    fail(f"{label} T1{lab}: forbidden option phrase '{bad}'")
            if cflat(plain_html(opt)) not in test_cf:
                fail(f"{label} T1{lab}: option not rendered in test: {opt}")
        # exactly one keyed correct option: key text shows only the chosen letter for this item
        idx = "ABCD".index(it["correct"])
        opt_plain = plain_html(it["options"][idx])
        stop = "" if opt_plain.endswith(".") else "."
        needle = cflat(f"Odpověď: {it['correct']}) {opt_plain}{stop}")
        if needle not in key_cf:
            fail(f"{label} T1{lab}: key correct option mismatch, missing '{needle}'")

        # Semantic validation of the question and all four options.
        qc = cflat(q_plain)
        oc = [cflat(o) for o in opts_plain]
        corr = oc[idx]
        matches = []
        if variant == "15":
            if lab == "a":
                if "mimorozsah" not in qc or "8bitového" not in qc or "doplňku" not in qc:
                    fail(f"{label} T1a: question does not ask about 8-bit two's complement range")
                vals = []
                for o in opts_plain:
                    if not re.fullmatch(r"-?\d+", o):
                        fail(f"{label} T1a: option is not an integer: {o}")
                    vals.append(int(o))
                matches = [not (-128 <= v <= 127) for v in vals]
                if sum(matches) != 1 or vals[idx] != 128 or len(set(vals)) != 4:
                    fail(f"{label} T1a: semantic option check failed: {vals}")
            elif lab == "b":
                if "definuje" not in qc or "f=o(g)" not in qc:
                    fail(f"{label} T1b: question does not ask for definition of f = O(g)")
                def is_big_o(o):
                    s = compact(o).lower()
                    return ("f(n)≤c·g(n)" in s and "n≥n0" in s
                            and "existují" in s)
                matches = [is_big_o(o) for o in opts_plain]
                d_compact = compact(opts_plain[3]).lower()
                if "g(n)≤c·f(n)" not in d_compact:
                    fail(f"{label} T1b: option D lacks reversed inequality g(n) <= c*f(n): {opts_plain[3]}")
                if "c·f(n)≤g(n)" in d_compact:
                    fail(f"{label} T1b: option D still contains equivalent inequality c*f(n) <= g(n)")
                if sum(matches) != 1:
                    fail(f"{label} T1b: not exactly one Big-O definition equivalent option: {opts_plain}")
            elif lab == "c":
                if "průměrné" not in qc or "vyhledání" not in qc or "klíče" not in qc or "o(1)" not in qc:
                    fail(f"{label} T1c: question does not ask for average O(1) key search")
                matches = [o.lower() == "hashovací tabulka" for o in opts_plain]
                if sum(matches) != 1 or corr != "hashovacítabulka":
                    fail(f"{label} T1c: expected Hashovací tabulka as unique O(1) structure: {opts_plain}")
            elif lab == "d":
                m = re.search(r"\((\d+)\s*B\).*?má\s+(\d+)\s+sloupce.*?od\s+0.*?"
                              r"Základní adresa je\s+(\d+).*?A\[(\d+)\]\[(\d+)\]",
                              q_plain, re.S)
                if not m:
                    fail(f"{label} T1d: cannot parse matrix parameters from question: {q_plain}")
                else:
                    size, cols, base, row, col = map(int, m.groups())
                    addr = base + (row * cols + col) * size
                    if addr != 1036:
                        fail(f"{label} T1d: recomputed address {addr} != 1036")
                    vals = []
                    for o in opts_plain:
                        if not re.fullmatch(r"\d+", o):
                            fail(f"{label} T1d: non-numeric address option: {o}")
                        vals.append(int(o))
                    matches = [v == addr for v in vals]
                    if sum(matches) != 1 or len(set(vals)) != 4:
                        fail(f"{label} T1d: semantic address options mismatch: {vals}")
            elif lab == "e":
                if "tautologie" not in qc or "každéohodnocení" not in qc:
                    fail(f"{label} T1e: question does not ask for a tautology")
                tables = [formula_table(o) for o in opts_plain]
                matches = [all(t) for t in tables]
                if sum(matches) != 1 or not all(tables[idx]):
                    fail(f"{label} T1e: not exactly one tautology option: {tables}")
                if len(set(tables)) != 4:
                    fail(f"{label} T1e: options are not logically distinct: {tables}")
            elif lab == "f":
                if "průchody" not in qc or "rostoucímpořadí" not in qc or "vyhledávacímstromem" not in qc:
                    fail(f"{label} T1f: question does not ask for ascending BST traversal")
                matches = [o.lower() == "inorder" for o in opts_plain]
                if sum(matches) != 1 or corr != "inorder":
                    fail(f"{label} T1f: expected Inorder as unique ascending traversal")
            elif lab == "g":
                if "aho-corasick" not in qc or "celkováčasová" not in qc:
                    fail(f"{label} T1g: question does not ask for Aho-Corasick total complexity")
                def norm_cx(o):
                    return o.lower().replace(" ", "")
                matches = [norm_cx(o) == "o(n+l+z)" for o in opts_plain]
                if sum(matches) != 1 or norm_cx(opts_plain[idx]) != "o(n+l+z)":
                    fail(f"{label} T1g: expected O(n + l + z) as unique complexity: {opts_plain}")
                if len({norm_cx(o) for o in opts_plain}) != 4:
                    fail(f"{label} T1g: complexity options not distinct")
            elif lab == "h":
                if "np-úplný" not in qc:
                    fail(f"{label} T1h: question does not ask for an NP-complete problem")
                matches = [("sat" in o.lower() and "splnitelnost" in o.lower())
                           for o in opts_plain]
                if sum(matches) != 1:
                    fail(f"{label} T1h: expected exactly one NP-complete problem (SAT): {opts_plain}")
        elif variant == "16A":
            if lab == "a":
                if "-3" not in qc or "8bitovém" not in qc or "doplňku" not in qc:
                    fail(f"{label} T1a: question does not ask for 8-bit two's complement of -3")
                bits = format((1 << 8) - 3, "08b")
                grouped = bits[:4] + " " + bits[4:]
                parsed = [re.sub(r"\s+", "", o) for o in opts_plain]
                matches = [p == bits for p in parsed]
                if sum(matches) != 1 or parsed[idx] != bits or grouped != "1111 1101":
                    fail(f"{label} T1a: semantic two's complement option mismatch: {parsed}")
                if len(set(parsed)) != 4:
                    fail(f"{label} T1a: bit options not distinct")
            elif lab == "b":
                if "nejhorší" not in qc or "binárníhohledání" not in qc:
                    fail(f"{label} T1b: question does not ask worst-case binary search complexity")
                def cx(o):
                    return o.lower().replace(" ", "")
                matches = [cx(o) == "o(logn)" for o in opts_plain]
                if sum(matches) != 1 or cx(opts_plain[idx]) != "o(logn)":
                    fail(f"{label} T1b: expected unique O(log n) option: {opts_plain}")
                if len({cx(o) for o in opts_plain}) != 4:
                    fail(f"{label} T1b: complexity options not distinct")
            elif lab == "c":
                if "kolize" not in qc or "hashovací" not in qc:
                    fail(f"{label} T1c: question does not ask about hash-table collision")
                matches = [("stejnouhodnotuhashovacífunkce" in cflat(o) or
                            ("stejnou" in o and "hashovací funkce" in o)) for o in opts_plain]
                if sum(matches) != 1 or "stejnou" not in corr or "hashovacífunkce" not in corr:
                    fail(f"{label} T1c: expected unique same-hash-value collision option: {opts_plain}")
            elif lab == "d":
                if "nesplnitelná" not in qc or "žádnéohodnocení" not in qc:
                    fail(f"{label} T1d: question does not ask for an unsatisfiable formula")
                tables = [formula_table(o) for o in opts_plain]
                matches = [not any(t) for t in tables]
                if sum(matches) != 1 or any(tables[idx]):
                    fail(f"{label} T1d: not exactly one unsatisfiable formula: {tables}")
                if len(set(tables)) != 4:
                    fail(f"{label} T1d: formula options not logically distinct: {tables}")
            elif lab == "e":
                m = re.search(r"formuli\s+(.+?)\?", q_plain)
                if not m or "kolikohodnocení" not in qc:
                    fail(f"{label} T1e: cannot parse formula/count question: {q_plain}")
                else:
                    expr = m.group(1)
                    variables = sorted(set(re.findall(r"x[1-9]", expr)))
                    cnt = sum(1 for bits in itertools.product((0, 1), repeat=len(variables))
                              if eval_bool_formula(expr, dict(zip(variables, bits))))
                    if cnt != 1:
                        fail(f"{label} T1e: recomputed satisfying count {cnt} != 1 for {expr}")
                    vals = []
                    for o in opts_plain:
                        if not re.fullmatch(r"\d+", o):
                            fail(f"{label} T1e: non-numeric count option: {o}")
                        vals.append(int(o))
                    matches = [v == cnt for v in vals]
                    if sum(matches) != 1 or len(set(vals)) != 4:
                        fail(f"{label} T1e: semantic count options mismatch: {vals}")
            elif lab == "f":
                if "huffmanověstromu" not in qc or "znaky" not in qc:
                    fail(f"{label} T1f: question does not ask where Huffman symbols are stored")
                matches = [o.lower() == "v listech" for o in opts_plain]
                if sum(matches) != 1 or corr != "vlistech":
                    fail(f"{label} T1f: expected unique 'v listech' option: {opts_plain}")
            elif lab == "g":
                if "bfs" not in qc or "datovoustrukturu" not in qc:
                    fail(f"{label} T1g: question does not ask which structure BFS uses")
                matches = [o.lower() == "fronta" for o in opts_plain]
                if sum(matches) != 1 or corr != "fronta":
                    fail(f"{label} T1g: expected unique fronta option for BFS: {opts_plain}")
            elif lab == "h":
                m = re.search(r"k\s+číslu\s+(\d+)\s+modulo\s+(\d+)", q_plain)
                if not m or "inverzní" not in qc:
                    fail(f"{label} T1h: question does not ask for modular inverse: {q_plain}")
                else:
                    a_val, mod = map(int, m.groups())
                    inv = pow(a_val, -1, mod)
                    if inv != 3 or (a_val * inv) % mod != 1:
                        fail(f"{label} T1h: recomputed inverse {inv} unexpected")
                    vals = []
                    for o in opts_plain:
                        if not re.fullmatch(r"\d+", o):
                            fail(f"{label} T1h: non-numeric inverse option: {o}")
                        vals.append(int(o))
                    matches = [v == inv for v in vals]
                    if sum(matches) != 1 or len(set(vals)) != 4:
                        fail(f"{label} T1h: semantic inverse options mismatch: {vals}")
        elif variant == "16B":
            if lab == "a":
                if "8bitovém dvojkovém doplňku" not in plain_html(it["question"]) \
                        or "1000 0000" not in plain_html(it["question"]):
                    fail(f"{label} T1a: question does not ask 8-bit two's complement of 1000 0000")
                signed = int("10000000", 2) - 256
                if signed != -128:
                    fail(f"{label} T1a: reference signed value {signed} != -128")
                vals = []
                for o in opts_plain:
                    if not re.fullmatch(r"-?\d+", o):
                        fail(f"{label} T1a: option is not an integer: {o}")
                    else:
                        vals.append(int(o))
                matches = [v == signed for v in vals]
                if (len(vals) != 4 or len(set(vals)) != 4 or sum(matches) != 1
                        or vals[idx] != signed):
                    fail(f"{label} T1a: semantic two's complement value mismatch: {vals}")
            elif lab == "b":
                if "roste asymptoticky nejpomaleji" not in plain_html(it["question"]).lower():
                    fail(f"{label} T1b: question does not ask slowest-growing function")
                def norm_fn(o):
                    return re.sub(r"\s+", " ", norm(o).lower()).strip()
                growth = ["log n", "n log n", "n²", "2^n"]
                vals = [norm_fn(o) for o in opts_plain]
                matches = [v == "log n" for v in vals]
                if len(set(vals)) != 4 or sum(matches) != 1 or vals[idx] != "log n":
                    fail(f"{label} T1b: slowest-growing option mismatch: {vals}")
                if set(vals) != set(growth):
                    fail(f"{label} T1b: unexpected growth options: {vals}")
            elif lab == "c":
                q = plain_html(it["question"]).lower()
                if "hashovací funkci" not in q or "vhodná" not in q:
                    fail(f"{label} T1c: question does not ask good hash-function property")
                matches = ["rovnoměrně" in o.lower() for o in opts_plain]
                if len(set(oc)) != 4 or sum(matches) != 1 or not matches[idx]:
                    fail(f"{label} T1c: expected unique uniform-distribution property: {opts_plain}")
            elif lab == "d":
                q = plain_html(it["question"])
                if "ekvivalentní" not in q.lower() or "x1 ⇒ x2" not in q:
                    fail(f"{label} T1d: question does not ask equivalent to x1 ⇒ x2: {q}")
                target = formula_table("x1 ⇒ x2")
                tables = [formula_table(o) for o in opts_plain]
                matches = [t == target for t in tables]
                if len(set(tables)) != 4 or sum(matches) != 1 or not matches[idx]:
                    fail(f"{label} T1d: implication-equivalent option mismatch: {tables}")
            elif lab == "e":
                q = plain_html(it["question"])
                if ("binárního vyhledávacího stromu" not in q
                        or "listů" not in q):
                    fail(f"{label} T1e: question does not ask BST leaf count: {q}")
                mkeys = re.search(r"klíče\s+([0-9,\s]+)\.", q)
                keys = [int(x) for x in mkeys.group(1).split(",")] if mkeys else []
                if keys != [5, 2, 8, 1, 3]:
                    fail(f"{label} T1e: unexpected BST keys {keys}")
                root, left, right, _h, _ino = bst_from_values(keys)
                nodes = set(keys)
                leaves = sum(1 for v in nodes if v not in left and v not in right)
                if leaves != 3:
                    fail(f"{label} T1e: recomputed BST leaf count {leaves} != 3")
                vals = []
                for o in opts_plain:
                    if not re.fullmatch(r"\d+", o):
                        fail(f"{label} T1e: non-numeric leaf option: {o}")
                    else:
                        vals.append(int(o))
                matches = [v == leaves for v in vals]
                if (len(vals) != 4 or len(set(vals)) != 4 or sum(matches) != 1
                        or vals[idx] != leaves):
                    fail(f"{label} T1e: leaf-count options mismatch: {vals}")
            elif lab == "f":
                q = plain_html(it["question"]).lower()
                if "huffmanově kódování" not in q or "jednoznačné dekódování" not in q:
                    fail(f"{label} T1f: question does not ask Huffman unique decoding property")
                matches = ["prefix" in o.lower() for o in opts_plain]
                if len(set(oc)) != 4 or sum(matches) != 1 or not matches[idx]:
                    fail(f"{label} T1f: expected unique prefix-free option: {opts_plain}")
            elif lab == "g":
                q = plain_html(it["question"]).lower()
                if "reprezentace grafu" not in q or "seznam jeho sousedů" not in q:
                    fail(f"{label} T1g: question does not ask neighbor-list representation: {q}")
                matches = [("seznam sousedů" in o.lower() or "adjacency list" in o.lower())
                           for o in opts_plain]
                if len(set(oc)) != 4 or sum(matches) != 1 or not matches[idx]:
                    fail(f"{label} T1g: adjacency-list option mismatch: {opts_plain}")
            elif lab == "h":
                q = plain_html(it["question"])
                if "Eulerovy funkce" not in q or "φ(15)" not in q:
                    fail(f"{label} T1h: question does not ask φ(15): {q}")
                phi15 = sum(1 for k in range(1, 16) if math.gcd(k, 15) == 1)
                if phi15 != 8:
                    fail(f"{label} T1h: recomputed φ(15) = {phi15} != 8")
                vals = []
                for o in opts_plain:
                    if not re.fullmatch(r"\d+", o):
                        fail(f"{label} T1h: non-numeric φ option: {o}")
                    else:
                        vals.append(int(o))
                matches = [v == phi15 for v in vals]
                if (len(vals) != 4 or len(set(vals)) != 4 or sum(matches) != 1
                        or vals[idx] != phi15):
                    fail(f"{label} T1h: φ(15) options mismatch: {vals}")
        if matches and (not matches[idx] or sum(bool(x) for x in matches) != 1):
            fail(f"{label} T1{lab}: keyed option {it['correct']} is not the unique semantic match")
    # Plan rule: no correct letter may appear more than 3 times.
    for letter in "ABCD":
        cnt = letters.count(letter)
        if cnt > 3:
            fail(f"{label}: correct letter {letter} used {cnt} times (max 3)")
    if variant == "16B":
        if letters != list("CADBADCB"):
            fail(f"{label}: variant B correct letters {letters} != CADBADCB")
        def cyclic(seq):
            for step in (1, -1):
                if all((ord(seq[i]) - ord(seq[i - 1])) % 4 == step % 4
                       for i in range(1, len(seq))):
                    return True
            return False
        if cyclic(letters):
            fail(f"{label}: variant B correct letters form cyclic pattern: {letters}")
    if max(letters.count(l) for l in "ABCD") <= 3:
        ok(f"{label}: MC 8 items x 4 options, semantic option checks, letters {''.join(letters)} (max <=3)")
    else:
        fail(f"{label}: MC letters not varied enough: {letters}")


def parse_edge_table(doc):
    """Parse the printed edge table rows (pair, weight) from rendered pages."""
    rows = set()
    for page in doc:
        words = page.get_text("words")
        header_y = None
        for w in words:
            if w[4] == "Hrana":
                header_y = w[1]
                break
        if header_y is None:
            continue
        stop_y = None
        for w in words:
            if w[4] == "Sousedy":
                stop_y = w[1]
                break
        by_y = {}
        for w in words:
            cy = (w[1] + w[3]) / 2
            if cy <= header_y + 2:
                continue
            if stop_y is not None and cy >= stop_y - 2:
                continue
            key = min(by_y, key=lambda k: abs(k - cy)) if by_y else cy
            if by_y and abs(key - cy) > 3:
                by_y[cy] = []
                key = cy
            by_y.setdefault(key, []).append(w)
        for ykey, ws in sorted(by_y.items()):
            toks = [w[4].strip() for w in sorted(ws, key=lambda w: w[0])]
            pair_i = None
            for i, tok in enumerate(toks):
                pair = re.fullmatch(r"([A-F])[–-]([A-F])", tok)
                if pair and i + 1 < len(toks) and toks[i + 1].isdigit():
                    a, b = sorted(pair.groups())
                    rows.add((a, b, int(toks[i + 1])))
            # ignore non-table lines
    return rows


def check_content(test, doc, key_doc, flat, cf, key_flat, key_cf):
    label = test["label"]
    variant = test["variant"]
    module = test["module"]
    TASKS = module.TASKS
    common_strings = ["Uzavřené otázky", "Vysvětlení hotového programu",
                      "Vlastní algoritmus", "Grafy", "V = {", "E = {",
                      "Sousedy vrcholů zpracovávejte v abecedním pořadí.",
                      "BFS i DFS váhy hran ignorují; BFS používá frontu, DFS je rekurzivní preorder a zaznamenejte pořadí prvního navštívení vrcholu.",
                      "Výška", "Inorder:", "Sem pište řešení"]
    for s in common_strings:
        if cflat(s) not in cf:
            fail(f"{label}: test PDF missing content '{s}'")
    for task in TASKS:
        for it in task["items"]:
            if it.get("question"):
                q_plain = cflat(plain_html(it["question"]))
                if q_plain not in cf:
                    fail(f"{label}: rendered test PDF missing question for task "
                         f"{task['id']} item {it.get('label')}: {plain_html(it['question'])[:80]}")
            for field in ("question", "answer", "rubric"):
                if field in it and not norm(str(it[field])):
                    fail(f"{label}: empty {field} in task {task['id']} item {it.get('label')}")
    if variant == "15":
        if cflat("S → aSb | ε") not in cf:
            fail(f"{label}: test PDF missing printed grammar S → aSb | ε")
    elif variant == "16A":
        if cflat("A → A + b | b") not in cf:
            fail(f"{label}: test PDF missing printed grammar A → A + b | b")
    elif variant == "16B":
        if cflat("S → S a | S b | c") not in cf:
            fail(f"{label}: test PDF missing printed grammar S → S a | S b | c")
    # Task 2 binary-search item states both conventions in the rendered test.
    q2c = plain_html(TASKS[1]["items"][2]["question"])
    for need in ("(l + r) // 2", "indexy od 0"):
        if need not in q2c or cflat(need) not in cf:
            fail(f"{label}: Task 2c question/test PDF missing stated convention '{need}'")
    if variant != "15" and "dny 1-5" not in flat.lower():
        fail(f"{label}: header missing 'dny 1–5'")
    if variant == "15":
        if "np-úplný" not in flat.lower():
            fail(f"{label}: missing Czech NP-complete wording 'NP-úplný'")
        if "aho-corasick" not in flat.lower():
            fail(f"{label}: missing Aho-Corasick wording")
    else:
        for bad in ("Aho-Corasick", "NP-úplný"):
            if cflat(bad) in cf:
                fail(f"{label}: days 1-5 test contains day-6 text '{bad}'")
    # graph edge table values rendered (pairs + weights parsed from PDF)
    graph = TASKS[5]
    for a, b, w in graph["edges"]:
        if cflat(f"{{{a},{b},{w}}}") not in cf:
            fail(f"{label}: graph definition missing edge {{{a},{b},{w}}}")
    printed_rows = parse_edge_table(doc)
    expected_rows = {tuple(sorted((a, b))) + (w,) for a, b, w in graph["edges"]}
    if printed_rows != expected_rows:
        fail(f"{label}: printed edge table rows {sorted(printed_rows)} != expected "
             f"{sorted(expected_rows)}")
    else:
        ok(f"{label}: printed edge table has all {len(expected_rows)} edges with weights")
    # 'Výška' blank line present
    if not re.search(r"výška\s*\(počet hran\)\s*:\s*_{4,}", flat.lower()):
        fail(f"{label}: missing 'Výška (počet hran): ____' blank")
    # key markers in test forbidden
    for marker in ("Body:", "Odpověď:", "Klíč:", "Správně:"):
        if cflat(marker) in cf:
            fail(f"{label}: test PDF contains key marker '{marker}'")
    # allowed label occurrence
    if cflat("Sem pište řešení") in cf:
        cnt = sum(1 for p in doc if cflat("Sem pište řešení") in cflat(p.get_text()))
        total = len(re.findall(r"sempišteřešení", cf))
        if total != 1:
            fail(f"{label}: 'Sem pište řešení' appears {total} times in test (expected 1)")
    # independence forbidden phrases
    forbidden = ["z části", "z výsledné", "z předchozí", "pomocí kódu z",
                 "z úlohy", "pomocí výsledku", "z bodu", "výsledek z",
                 "výše vypočten", "z předchozího"]
    flat_l = flat.lower()
    for phrase in forbidden:
        pattern = r"\s+".join(re.escape(w) for w in norm(phrase).lower().split())
        if re.search(pattern, flat_l):
            fail(f"{label}: test PDF contains forbidden dependency phrase '{phrase}'")
    hint_forbidden = ["správná odpověď", "správně je", "řešení je", "výsledek je",
                      "odpověď je", "nápověda", "vodítko", "vzorové řešení",
                      "zde je návod", "postupujte takto", "tip:"]
    for phrase in hint_forbidden:
        pattern = r"\s+".join(re.escape(w) for w in norm(phrase).lower().split())
        if re.search(pattern, flat_l):
            fail(f"{label}: test PDF contains forbidden hint phrase '{phrase}'")
    ok(f"{label}: content/independence/hint/key-marker wording checks done")

    # key completeness
    expected_body = sum(len(t["items"]) for t in TASKS if t["kind"] != "own_algo") + 4
    body_count = len(re.findall(r"Body\s*:", key_flat))
    if body_count != expected_body:
        fail(f"{label}: key has {body_count} 'Body:' allocations, expected {expected_body}")
    else:
        ok(f"{label}: key has {body_count} 'Body:' point allocations")
    odp_count = len(re.findall(r"Odpověď\s*:", key_flat))
    expected_odp = sum(len(t["items"]) for t in TASKS if t["kind"] != "own_algo")
    if odp_count != expected_odp:
        fail(f"{label}: key has {odp_count} 'Odpověď:' markers, expected {expected_odp}")
    else:
        ok(f"{label}: key has {odp_count} 'Odpověď:' item markers")
    if "Klíč:" not in key_flat or "Přijímaná řešení:" not in key_flat:
        fail(f"{label}: key missing Task 4 'Klíč:' / 'Přijímaná řešení:'")
    else:
        ok(f"{label}: key has Task 4 Klíč + rubric")
    if variant == "16B":
        t4_exact = ("slovní řešení bez kódu nebo pseudokódu získá nejvýše 4 z 10 b "
                    "(nejvýše 3 b za popsaný algoritmus a nejvýše 1 b za složitost).")
        t7d_exact = ("1 b za obě definice (0,5 b řetězení, 0,5 b otevřené adresování), "
                     "1 b za jednu platnou výhodu u každé metody (0,5 b za každou), "
                     "1 b za jednu platnou nevýhodu u každé metody (0,5 b za každou).")
        if cflat(t4_exact) not in key_cf:
            fail(f"{label}: rendered key missing exact B Task 4 verbal cap rubric")
        else:
            ok(f"{label}: rendered key has exact B Task 4 verbal cap 4 z 10 b rubric")
        if cflat(t7d_exact) not in key_cf:
            fail(f"{label}: rendered key missing exact B Task 7d 3-point rubric")
        else:
            ok(f"{label}: rendered key has exact B Task 7d 3-point rubric")
    # every item rubric / T4 rubric field is rendered in the key
    key_cf_checked = key_cf
    for task in TASKS:
        if task["kind"] == "own_algo":
            for field in ("rubric_algo", "rubric_complexity",
                          "rubric_edges", "rubric_verbal"):
                if cflat(plain_html(task[field])) not in key_cf_checked:
                    fail(f"{label}: key missing Task 4 {field}")
        else:
            for it in task["items"]:
                if cflat(plain_html(it.get("rubric", ""))) not in key_cf_checked:
                    fail(f"{label}: key missing rubric for task {task['id']} "
                         f"item {it.get('label')}")

    # Point totals and numeric rubric allocations (primary awards only).
    def primary_points(text):
        cleaned = re.sub(r"\([^()]*\)", "", norm(text))
        total = 0
        clauses = []
        for seg in re.split(r";", cleaned):
            # A comma starts a new award only when followed by a numeric
            # allocation ("1 b ..."); commas before "pokud" stay attached
            # so the conditional clause is skipped as a whole.
            clauses.extend(re.split(r",(?=\s*\d+\s*b\b)", seg))
        for clause in clauses:
            low = clause.lower()
            if any(k in low for k in ("pokud", "částečně", "při jedné chybě",
                                       "nejvýše", "z 10 b")):
                continue
            total += sum(int(x) for x in re.findall(r"(\d+)\s*b\b", clause))
        return total

    total_points = 0
    for task in TASKS:
        if task["kind"] == "own_algo":
            if task["points"] != 10:
                fail(f"{label}: Task {task['id']} points {task['points']} != 10")
            total_points += task["points"]
            for field in ("rubric_algo", "rubric_complexity",
                          "rubric_edges", "rubric_verbal"):
                rp = plain_html(task[field])
                if not re.search(r"\d+\s*b", rp):
                    fail(f"{label}: Task {task['id']} {field} has no numeric points")
        else:
            task_item_sum = sum(int(it.get("points", 0)) for it in task["items"])
            if task_item_sum != task["points"]:
                fail(f"{label}: Task {task['id']} item points sum {task_item_sum} != {task['points']}")
            total_points += task_item_sum
            for it in task["items"]:
                rp = plain_html(it.get("rubric", ""))
                got = primary_points(rp)
                if got != int(it.get("points", 0)):
                    fail(f"{label}: Task {task['id']} item {it.get('label')} rubric "
                         f"primary point sum {got} != item points {it['points']}")
    if total_points != 60:
        fail(f"{label}: total point sum {total_points} != 60")
    # Parse rendered key item bodies and verify their numeric point allocations.
    key_norm = norm(pdf_text(key_doc))
    blocks = list(re.finditer(
        r"(?<![A-Za-z0-9])([a-h])\)\s*Odpověď:\s*(.*?)\s+Body:\s*(.*?)"
        r"(?=\s+[a-h]\)\s*Odpověď:|\s+Úloha\s+\d+\s+|$)",
        key_norm, re.S))
    ordered = [(task, it) for task in TASKS if task["kind"] != "own_algo"
               for it in task["items"]]
    if len(blocks) != len(ordered):
        fail(f"{label}: parsed {len(blocks)} rendered key bodies, expected {len(ordered)}")
    else:
        for m, (task, it) in zip(blocks, ordered):
            if m.group(1) != it["label"]:
                fail(f"{label}: rendered key body label {m.group(1)} != {it['label']} "
                     f"for task {task['id']}")
            body_pts = primary_points(m.group(3))
            if body_pts != int(it["points"]):
                fail(f"{label}: rendered key Task {task['id']} {it['label']} body "
                     f"point sum {body_pts} != {it['points']} ({m.group(3)[:90]})")
    # Task 4 rendered Body allocations: 5 + 3 + 2 = 10 (complexity 2 + 1 = 3).
    t4seg = re.search(r"Úloha\s+4\b.*?(?=Úloha\s+5\b|$)", key_norm, re.S)
    if not t4seg:
        fail(f"{label}: Task 4 segment not found in rendered key")
    else:
        part = t4seg.group(0)
        if len(re.findall(r"Body\s*:", part)) != 4:
            fail(f"{label}: Task 4 key segment does not have 4 Body allocations")
        for lead in ("5 b", "3 b", "2 b"):
            if not re.search(rf"\b{lead}\b", norm(part)):
                fail(f"{label}: Task 4 key segment missing '{lead}' allocation")
        if "2 b" not in part or "1 b" not in part:
            fail(f"{label}: Task 4 complexity suballocation 2 b + 1 b missing")
        if not re.search(r"z\s+10\s*b", norm(part)) or "4 z 10" not in part:
            fail(f"{label}: Task 4 verbal cap 4 z 10 b missing")


def check_math(test, doc, key_doc):
    label = test["label"]
    variant = test["variant"]
    TASKS = test["module"].TASKS
    test_flat = norm(pdf_text(doc))
    test_cf = cflat(pdf_text(doc))
    key_plain_all = norm(plain_html(pdf_text(key_doc)))
    key_cf = cflat(pdf_text(key_doc))

    def ans(task_idx, item_idx=0):
        return plain_html(TASKS[task_idx]["items"][item_idx]["answer"])

    def acompact(task_idx, item_idx=0):
        return cflat(ans(task_idx, item_idx))

    # Rendered key answers extracted from the key PDF (not builder strings).
    key_norm_text = norm(pdf_text(key_doc))
    key_blocks = list(re.finditer(
        r"(?<![A-Za-z0-9])([a-h])\)\s*Odpověď:\s*(.*?)\s+Body:\s*(.*?)"
        r"(?=\s+[a-h]\)\s*Odpověď:|\s+Úloha\s+\d+\s+|$)",
        key_norm_text, re.S))
    ordered_items = [(ti, ii, it)
                     for ti, task in enumerate(TASKS) if task["kind"] != "own_algo"
                     for ii, it in enumerate(task["items"])]
    RANS = {}
    if len(key_blocks) != len(ordered_items):
        fail(f"{label}: rendered key answers parsed {len(key_blocks)} != {len(ordered_items)}")
    else:
        for m, (ti, ii, it) in zip(key_blocks, ordered_items):
            if m.group(1) != it["label"]:
                fail(f"{label}: rendered key answer label {m.group(1)} != {it['label']} "
                     f"for task idx {ti}")
            RANS[(ti, ii)] = norm(m.group(2))

    def rans(task_idx, item_idx=0):
        return RANS.get((task_idx, item_idx), "")

    def rcompact(task_idx, item_idx=0):
        return cflat(rans(task_idx, item_idx))

    def require_rendered(task_idx, item_idx, needles, what):
        rtext = rans(task_idx, item_idx)
        rc = cflat(rtext)
        for needle in needles:
            if cflat(needle) not in rc:
                fail(f"{label}: rendered key PDF {what} missing '{needle}' "
                     f"(got: {rtext[:160]})")

    # ---- Task 1 math / MC correctness
    mc = TASKS[0]["items"]

    def correct_opt(i):
        it = mc[i]
        return norm(plain_html(it["options"]["ABCD".index(it["correct"])]))

    if variant == "15":
        # a) value outside 8-bit two's complement range
        vals = [-128, -1, 128, 0]
        outside = [v for v in vals if not (-128 <= v <= 127)]
        if correct_opt(0) != str(outside[0]) or outside != [128]:
            fail(f"{label}: MC a correct option {correct_opt(0)} != 128 outside 8-bit range")
        # d) address A[2][1]
        addr = 1000 + (2 * 4 + 1) * 4
        if addr != 1036 or correct_opt(3) != str(addr):
            fail(f"{label}: MC d address option {correct_opt(3)} != {addr}")
        # e) tautology check x1 or not x1 over 2 vars
        taut = all((a or (not a)) for a in (False, True))
        if not taut or correct_opt(4) != "x1 ∨ ¬x1":
            fail(f"{label}: MC e tautology option mismatch")
        # f) BST ascending traversal inorder
        if correct_opt(5).lower() != "inorder":
            fail(f"{label}: MC f correct option is not Inorder")
        if "o(n+l+z)" != correct_opt(6).lower().replace(" ", ""):
            fail(f"{label}: MC g complexity option mismatch")
        # h) SAT NP-complete
        if "sat" not in correct_opt(7).lower():
            fail(f"{label}: MC h option is not SAT")
    elif variant == "16A":
        # a) two's complement of -3
        val = (1 << 8) - 3
        bits8 = format(val, "08b")
        grouped = bits8[:4] + " " + bits8[4:]
        if grouped != "1111 1101" or correct_opt(0) != grouped:
            fail(f"{label}: MC a two's complement option {correct_opt(0)} != {grouped}")
        # d) unsatisfiable x1 and not x1
        unsat = all(not (a and (not a)) for a in (False, True))
        if not unsat or correct_opt(3).lower() != "x1 ∧ ¬x1":
            fail(f"{label}: MC d unsatisfiable option mismatch")
        # e) count satisfying assignments x1 and x2 = 1
        sat_cnt = sum(1 for a, b in itertools.product((0, 1), repeat=2) if a and b)
        if str(sat_cnt) != correct_opt(4):
            fail(f"{label}: MC e satisfying count option {correct_opt(4)} != {sat_cnt}")
        # f) Huffman leaves
        if correct_opt(5).lower() != "v listech":
            fail(f"{label}: MC f Huffman option mismatch")
        # g) BFS queue
        if correct_opt(6).lower() != "fronta":
            fail(f"{label}: MC g BFS structure mismatch")
        # h) inverse 5 mod 7
        inv = pow(5, -1, 7)
        if inv != 3 or correct_opt(7) != str(inv):
            fail(f"{label}: MC h inverse option {correct_opt(7)} != {inv}")
    else:
        # variant B Task 1 answers
        signed = int("10000000", 2) - 256
        if signed != -128 or correct_opt(0) != "-128":
            fail(f"{label}: MC B-a option {correct_opt(0)} != -128")
        if correct_opt(1) != "log n":
            fail(f"{label}: MC B-b option {correct_opt(1)} != log n")
        if "rovnoměrně" not in correct_opt(2).lower():
            fail(f"{label}: MC B-c option {correct_opt(2)} is not uniform distribution")
        if formula_table(correct_opt(3)) != formula_table("x1 ⇒ x2"):
            fail(f"{label}: MC B-d option {correct_opt(3)} not equivalent to x1 ⇒ x2")
        root, left, right, _h, _ino = bst_from_values([5, 2, 8, 1, 3])
        leaves = sum(1 for v in (5, 2, 8, 1, 3) if v not in left and v not in right)
        if leaves != 3 or correct_opt(4) != "3":
            fail(f"{label}: MC B-e option {correct_opt(4)} != leaves {leaves}")
        if "prefix" not in correct_opt(5).lower():
            fail(f"{label}: MC B-f option {correct_opt(5)} is not prefix-free property")
        if "seznam sousedů" not in correct_opt(6).lower():
            fail(f"{label}: MC B-g option {correct_opt(6)} is not adjacency list")
        phi15 = sum(1 for k in range(1, 16) if math.gcd(k, 15) == 1)
        if phi15 != 8 or correct_opt(7) != "8":
            fail(f"{label}: MC B-h option {correct_opt(7)} != φ(15) = {phi15}")
    ok(f"{label}: Task 1 MC math checks done")

    # ---- Task 2 calculations
    t2 = TASKS[1]["items"]
    # a) hex to decimal
    q_a_plain = plain_html(t2[0]["question"])
    mhex = re.search(r"([0-9A-F]+)<sub>16</sub>", t2[0]["question"])
    if not mhex:
        fail(f"{label}: cannot parse hex from T2a: {q_a_plain}")
    else:
        hx = mhex.group(1)
        dec = int(hx, 16)
        exp_dec = {"15": 1001, "16A": 948, "16B": 679}[variant]
        if dec != exp_dec:
            fail(f"{label}: hex {hx} -> {dec}, expected {exp_dec}")
        if str(dec) not in acompact(1, 0):
            fail(f"{label}: T2a key answer missing {dec}")
        digits = [int(ch, 16) for ch in hx]
        terms = [d * 16 ** (len(digits) - 1 - i) for i, d in enumerate(digits)]
        require_rendered(1, 0, [hx, str(dec)] + [str(t) for t in terms if t],
                         f"T2a hex->dec ({hx}={dec})")
    # b) two's complement (15: -29, B: -42) or fractional binary (A: 0,4375)
    if variant in ("15", "16B"):
        q_b = plain_html(t2[1]["question"])
        mneg = re.search(r"číslo\s+(-?\d+)", q_b)
        n = int(mneg.group(1)) if mneg else (-29 if variant == "15" else -42)
        if not (-128 <= n <= 127) or not str(n).startswith("-"):
            fail(f"{label}: T2b parsed negative number unexpected: {n}")
        val = n & 0xFF
        bits = format(val, "08b")
        grouped = bits[:4] + " " + bits[4:]
        hexv = format(val, "02X")
        exp_grouped, exp_hex = {("15"): ("1110 0011", "E3"),
                                ("16B"): ("1101 0110", "D6")}[variant]
        if grouped != exp_grouped or hexv != exp_hex:
            fail(f"{label}: T2b recomputed {grouped} / {hexv} != {exp_grouped}/{exp_hex}")
        ac = acompact(1, 1)
        if cflat(grouped) not in ac or cflat(hexv) not in ac:
            fail(f"{label}: T2b key missing {grouped} / {hexv}")
        needles = [grouped, hexv, str(n)]
        if variant == "16B":
            needles += ["-128", "127", "rozsahu"]
            if "8bitovém dvojkovém doplňku" not in q_b:
                fail(f"{label}: T2b question missing 8bitový dvojkový doplněk")
        require_rendered(1, 1, needles,
                         f"T2b two's complement ({grouped}, {hexv})")
    elif variant == "16A":
        mfrac = re.search(r"0,(\d+)", plain_html(t2[1]["question"]))
        from fractions import Fraction
        frac = Fraction(int(mfrac.group(1)), 10 ** len(mfrac.group(1))) if mfrac else Fraction(7, 16)
        x = frac
        bits = ""
        steps = []
        for _ in range(4):
            def decstr(fr):
                s = f"{float(fr):.10f}".rstrip("0")
                if s.endswith("."):
                    s += "0"
                return s.replace(".", ",")
            left = x
            doubled = x * 2
            b = int(doubled)
            steps.append(f"{decstr(left)}·2 = {decstr(doubled)} → {b}")
            x = doubled - b
            bits += str(b)
        if bits != "0111":
            fail(f"{label}: T2b fractional recomputation {bits} != 0111")
        if cflat("0," + bits) not in acompact(1, 1):
            fail(f"{label}: T2b key missing 0,{bits}")
        require_rendered(1, 1, steps + ["0," + bits],
                         f"T2b fractional binary steps/result 0,{bits}")
    # c) binary search mids
    q_c_plain = plain_html(t2[2]["question"])
    marr = re.search(r"\[([0-9,\s]+)\]", q_c_plain)
    mtgt = re.search(r"hodnotu\s+(\d+)", q_c_plain)
    arr = [int(x) for x in marr.group(1).split(",")] if marr else []
    target = int(mtgt.group(1)) if mtgt else 0
    if arr != sorted(arr) or target not in arr:
        fail(f"{label}: T2c invalid sorted array/target")
    mids, vals, found = binary_search_mids(arr, target)
    exp_mids = [4, 6]
    exp_vals = {"15": [21, 37], "16A": [29, 47], "16B": [19, 27]}[variant]
    exp_count = 2
    if not found or mids != exp_mids or vals != exp_vals:
        fail(f"{label}: T2c binary search gave mids {mids} vals {vals}, expected {exp_mids}/{exp_vals}")
    ac = acompact(1, 2)
    for m, v in zip(mids, vals):
        if cflat(f"index {m}") not in ac:
            fail(f"{label}: T2c key missing index {m}")
        if cflat(f"hodnota {v}") not in ac:
            fail(f"{label}: T2c key missing value {v}")
    if cflat(f"počet porovnání: {len(mids)}") not in ac:
        fail(f"{label}: T2c key missing comparison count {len(mids)}")
    require_rendered(1, 2,
                     [f"index {m}" for m in mids] + [f"hodnota {v}" for v in vals]
                     + [f"počet porovnání: {len(mids)}"],
                     f"T2c binary search mids {mids}/{vals} count {len(mids)}")
    # d) address formula
    q_d_plain = plain_html(t2[3]["question"])
    mb = re.search(r"(?:adrese|adresa|je)\s+(\d+)", q_d_plain)
    mc = re.search(r"(\d+)\s+sloupců", q_d_plain)
    mpair = re.findall(r"A\[(\d+)\]\[(\d+)\]", q_d_plain)
    if not mb or not mc or not mpair:
        fail(f"{label}: cannot parse T2d address question: {q_d_plain}")
    else:
        base, cols = int(mb.group(1)), int(mc.group(1))
        r, c = int(mpair[-1][0]), int(mpair[-1][1])
        exp_addr = {"15": 4104, "16A": 5100, "16B": 3068}[variant]
        addr = base + (r * cols + c) * 4
        if addr != exp_addr:
            fail(f"{label}: T2d address {addr} != {exp_addr}")
        if str(addr) not in acompact(1, 3):
            fail(f"{label}: T2d key missing address {addr}")
        require_rendered(1, 3, [f"{base} + ({r}·{cols} + {c})·4", str(addr)],
                         f"T2d address formula/result {addr}")
    ok(f"{label}: Task 2 calculation checks done (builder + rendered key)")

    # ---- Task 3 code analysis
    code = TASKS[2]["code"]
    for bad_name in ("najdi_spoj", "sift_down", "nej"):
        if bad_name in code:
            fail(f"{label}: T3 code uses revealing name '{bad_name}'")
    ns = {}
    exec(code, ns)
    if variant == "15":
        fn = ns.get("f")
        if not callable(fn):
            fail(f"{label}: T3 function f not defined by code")
        else:
            got = fn([1, 3, 5, 7], [2, 3, 4])
            if got != 1 or "vrátí1" not in acompact(2, 3):
                fail(f"{label}: T3 sample result {got} != 1")
            # independent behavior probes: first common index or -1 for none
            probes = [([1, 3, 5, 7], [2, 3, 4], 1), ([1, 2], [3, 4], -1),
                      ([1, 3], [1, 3], 0), ([2, 4, 6], [1, 3], -1)]
            for aa, bb, exp in probes:
                if fn(list(aa), list(bb)) != exp:
                    fail(f"{label}: T3 f probe {aa}/{bb} did not return {exp}")
            require_rendered(2, 0, ["index", "společného prvku", "-1",
                                    "vzestupně setříděné"],
                             "T3a return value/sorted precondition")
            require_rendered(2, 1, ["O(|A| + |B|)", "O(1)"],
                             "T3b time/memory complexity")
            require_rendered(2, 2, ["A[i] < B[j]", "zvýšit i", "zvýší j",
                                    "setřídění"],
                             "T3c branch reasoning")
            require_rendered(2, 3, [f"Vrátí {got}", f"A[{got}]"],
                             f"T3d sample result {got}")
    elif variant == "16A":
        fn = ns.get("uprav")
        if not callable(fn):
            fail(f"{label}: T3 function uprav not defined by code")
        else:
            A = [10, 20, 25, 8, 5, 15]
            # input child subtrees must already satisfy max-heap property
            input_heaps = all(A[(k - 1) // 2] >= A[k] for k in range(3, len(A)))
            if not input_heaps:
                fail(f"{label}: T3 input child subtrees are not max-heaps")
            arr_mut = list(A)
            fn(arr_mut, 0)
            got = arr_mut
            expected = ref_sift_down(A, 0)
            if expected != [25, 20, 15, 8, 5, 10]:
                fail(f"{label}: independent sift-down gives {expected}")
            if got != expected:
                fail(f"{label}: T3 code result {got} != {expected}")
            if not all(got[(k - 1) // 2] >= got[k] for k in range(1, len(got))):
                fail(f"{label}: T3 result {got} does not satisfy max-heap property")
            if cflat("[25, 20, 15, 8, 5, 10]") not in acompact(2, 3):
                fail(f"{label}: T3 key missing result array")
            require_rendered(2, 0, ["max-haldy", "podstromy", "větším", "None"],
                             "T3a max-heap property/precondition")
            require_rendered(2, 1, ["O(log n)", "O(1)", "výšku stromu"],
                             "T3b time/memory complexity")
            require_rendered(2, 2, ["k by zůstalo rovno i", "donekonečna",
                                    "while True"],
                             "T3c missing-condition infinite loop")
            require_rendered(2, 3, [str(expected)],
                             f"T3d resulting array {expected}")
    else:
        if "def f(A, x):" not in code:
            fail(f"{label}: T3 B code missing 'def f(A, x):'")
        fn = ns.get("f")
        if not callable(fn):
            fail(f"{label}: T3 B function f not defined by code")
        else:
            probes = [([2, 4, 6, 8], 5, -1), ([2, 4, 6, 8], 6, 2),
                      ([2, 4, 6, 8], 2, 0), ([2, 4, 6, 8], 8, 3),
                      ([1, 3, 5, 7], 1, 0), ([1, 3, 5, 7], 8, -1),
                      ([], 5, -1), ([2, 4, 6, 8], 9, -1)]
            for arr_in, x_in, exp in probes:
                got = fn(list(arr_in), x_in)
                if got != exp:
                    fail(f"{label}: T3 B f({arr_in}, {x_in}) = {got} != {exp}")
            got_dup = fn([1, 2, 2, 2, 3], 2)
            if got_dup not in (1, 2, 3):
                fail(f"{label}: T3 B duplicate probe returned {got_dup}")
            if fn([2, 4, 6, 8], 5) != -1:
                fail(f"{label}: T3 B [2,4,6,8], x=5 did not return -1")
            if cflat("def f(A, x):") not in test_cf:
                fail(f"{label}: T3 B code signature not rendered in test PDF")
            require_rendered(2, 0, ["hledá", "index", "-1",
                                    "vzestupně setříděné", "duplicit"],
                             "T3a purpose/return/sorted precondition")
            require_rendered(2, 1, ["O(log n)", "O(1)", "polovinu"],
                             "T3b time/memory complexity")
            require_rendered(2, 2, ["A[m] < x", "l = m + 1", "r = m - 1",
                                    "polovinu"],
                             "T3c branch reasoning/halving")
            require_rendered(2, 3, ["Vrátí -1", "m = 1", "m = 2"],
                             "T3d sample result -1")
    ok(f"{label}: Task 3 code analysis checks done (builder + rendered key)")

    # ---- Task 4 own algorithm: brute force + random
    t4 = TASKS[3]
    sample_code = t4["sample_code"]
    ns4 = {}
    exec(sample_code, ns4)
    if variant == "15":
        fname = "chybejici"
        ref = ref_chybejici
    elif variant == "16A":
        fname = "nejvetsi_rozdil"
        ref = ref_nejvetsi_rozdil
    else:
        fname = "pocet_pari"
        ref = ref_pocet_pari
        if sample_code != bft16b.KEY_CODE:
            fail(f"{label}: Task 4 sample_code is not builder KEY_CODE")
        if "def pocet_pari(A, c):" not in sample_code:
            fail(f"{label}: Task 4 KEY_CODE missing 'def pocet_pari(A, c):'")
    if fname not in ns4 or not callable(ns4[fname]):
        fail(f"{label}: Task 4 sample code does not define {fname}")
    else:
        fn4 = ns4[fname]
        if variant == "15":
            examples = [([3, 4, -1, 1], 2), ([1, 2, 3], 4), ([2, 2, 2], 1)]
            for arr_in, exp in examples:
                got = fn4(list(arr_in))
                if got != exp or ref(list(arr_in)) != exp:
                    fail(f"{label}: T4 example {arr_in} -> {got}, expected {exp}")
                if str(exp) not in plain_html(t4["answer_intro"]):
                    fail(f"{label}: T4 key answer_intro missing example result {exp}")
                if cflat(str(arr_in)) not in test_cf:
                    fail(f"{label}: T4 example {arr_in} not printed in test")
            # exhaustive small arrays incl. empty, duplicates, negatives
            for n in range(0, 6):
                for tup in itertools.product(range(-2, 4), repeat=n):
                    arr_in = list(tup)
                    if fn4(list(arr_in)) != ref(list(arr_in)):
                        fail(f"{label}: T4 brute force mismatch {arr_in}: "
                             f"{fn4(list(arr_in))} != {ref(list(arr_in))}")
                        break
                else:
                    continue
                break
            rng = random.Random(12345)
            for _ in range(300):
                n = rng.randint(0, 12)
                arr_in = [rng.randint(-20, 20) for _ in range(n)]
                if fn4(list(arr_in)) != ref(list(arr_in)):
                    fail(f"{label}: T4 random mismatch {arr_in}: "
                         f"{fn4(list(arr_in))} != {ref(list(arr_in))}")
                    break
            edge_cases = [[], [1], [-1], [1, 2, 3], [2, 2, 2], [-5, 4, -1, 1]]
            for arr_in in edge_cases:
                if fn4(list(arr_in)) != ref(list(arr_in)):
                    fail(f"{label}: T4 edge case mismatch {arr_in}")
        elif variant == "16A":
            examples = [([3, 1, 4, 2, 5], 4), ([5, 4, 3], -1), ([2, 2], 0)]
            for arr_in, exp in examples:
                got = fn4(list(arr_in))
                if got != exp or ref(list(arr_in)) != exp:
                    fail(f"{label}: T4 example {arr_in} -> {got}, expected {exp}")
                if str(exp) not in plain_html(t4["answer_intro"]):
                    fail(f"{label}: T4 key answer_intro missing example result {exp}")
                if cflat(str(arr_in)) not in test_cf:
                    fail(f"{label}: T4 example {arr_in} not printed in test")
            for n in range(0, 6):
                for tup in itertools.product(range(-2, 4), repeat=n):
                    arr_in = list(tup)
                    if fn4(list(arr_in)) != ref(list(arr_in)):
                        fail(f"{label}: T4 brute force mismatch {arr_in}: "
                             f"{fn4(list(arr_in))} != {ref(list(arr_in))}")
                        break
                else:
                    continue
                break
            rng = random.Random(12345)
            for _ in range(300):
                n = rng.randint(0, 12)
                arr_in = [rng.randint(-20, 20) for _ in range(n)]
                if fn4(list(arr_in)) != ref(list(arr_in)):
                    fail(f"{label}: T4 random mismatch {arr_in}: "
                         f"{fn4(list(arr_in))} != {ref(list(arr_in))}")
                    break
            edge_cases = [[], [1], [-1], [1, 2, 3], [2, 2, 2], [5, 4, 3]]
            for arr_in in edge_cases:
                if fn4(list(arr_in)) != ref(list(arr_in)):
                    fail(f"{label}: T4 edge case mismatch {arr_in}")
        else:
            examples = [([1, 2, 3, 4], 5, 2), ([2, 2, 2], 4, 3), ([1, 2], 7, 0)]
            for arr_in, c_in, exp in examples:
                got = fn4(list(arr_in), c_in)
                if got != exp or ref(list(arr_in), c_in) != exp:
                    fail(f"{label}: T4 B example {arr_in}, c={c_in} -> {got}, expected {exp}")
                if str(exp) not in plain_html(t4["answer_intro"]):
                    fail(f"{label}: T4 B key answer_intro missing example result {exp}")
                if cflat(str(arr_in)) not in test_cf or cflat(f"c = {c_in}") not in test_cf:
                    fail(f"{label}: T4 B example {arr_in}, c={c_in} not printed in test")
            # exhaustive small arrays/c targets: empty, one element, duplicates, negatives
            for n in range(0, 5):
                for tup in itertools.product(range(-2, 3), repeat=n):
                    arr_in = list(tup)
                    for c_in in range(-4, 5):
                        got = fn4(list(arr_in), c_in)
                        exp = ref(list(arr_in), c_in)
                        if got != exp:
                            fail(f"{label}: T4 B brute force mismatch "
                                 f"{arr_in}, c={c_in}: {got} != {exp}")
                            break
                    else:
                        continue
                    break
            rng = random.Random(54321)
            for _ in range(400):
                n = rng.randint(0, 14)
                arr_in = [rng.randint(-20, 20) for _ in range(n)]
                c_in = rng.randint(-40, 40)
                if fn4(list(arr_in), c_in) != ref(list(arr_in), c_in):
                    fail(f"{label}: T4 B random mismatch {arr_in}, c={c_in}: "
                         f"{fn4(list(arr_in), c_in)} != {ref(list(arr_in), c_in)}")
                    break
            edge_cases = [([], 0), ([1], 1), ([2, 2, 2], 4), ([-5, 5, 0, -5], 0),
                          ([-3, -2, -1], -5), ([1, 2, 3, 4], 5), ([1, 2], 7),
                          ([-10, 10, 0, 0], 0)]
            for arr_in, c_in in edge_cases:
                if fn4(list(arr_in), c_in) != ref(list(arr_in), c_in):
                    fail(f"{label}: T4 B edge case mismatch {arr_in}, c={c_in}")
            if fn4([2, 2, 2], 4) != 3 or fn4([1, 2, 3, 4], 5) != 2 or fn4([1, 2], 7) != 0:
                fail(f"{label}: T4 B expected example values 2/3/0 failed")
            if cflat("def pocet_pari(A, c):") not in key_cf:
                fail(f"{label}: T4 B key PDF missing pocet_pari code")
            if cflat(sample_code) not in key_cf:
                fail(f"{label}: T4 B key PDF does not match KEY_CODE exactly")
            for token in ("Přijímaná řešení", "hashovací tabulkou", "tříděním",
                          "dvěma ukazateli", "dvěma cykly", "O(n)", "O(n log n)",
                          "O(n²)", "4 z 10 b", "slovní řešení bez kódu"):
                if cflat(token) not in key_cf:
                    fail(f"{label}: T4 B rendered key missing '{token}'")
        if cflat(f"def {fname}") not in key_cf:
            fail(f"{label}: T4 key PDF missing sample code for {fname}")
    ok(f"{label}: Task 4 brute-force/random checks done")

    # ---- Task 5 truth table, UDNF, BST, perfect tree
    t5 = TASKS[4]["items"]
    if variant == "15":
        exp_vals = [1, 0, 1, 0, 0, 0, 1, 0]
        exp_minterms = {("0", "0", "0"), ("0", "1", "0"), ("1", "1", "0")}
        bst_vals = [7, 3, 10, 1, 5, 8, 12, 4]
        exp_height, exp_inorder = 3, [1, 3, 4, 5, 7, 8, 10, 12]
        perfect_n, exp_h, exp_leaves = 31, 4, 16
    elif variant == "16A":
        exp_vals = [0, 0, 1, 0, 1, 0, 1, 0]
        exp_minterms = {("0", "1", "0"), ("1", "0", "0"), ("1", "1", "0")}
        bst_vals = [9, 4, 12, 2, 6, 11, 15, 5]
        exp_height, exp_inorder = 3, [2, 4, 5, 6, 9, 11, 12, 15]
        perfect_n, exp_h, exp_leaves = 127, 6, 64
    else:
        exp_vals = [0, 1, 0, 1, 1, 1, 0, 0]
        exp_minterms = {("0", "0", "1"), ("0", "1", "1"),
                        ("1", "0", "0"), ("1", "0", "1")}
        bst_vals = [8, 3, 10, 1, 6, 14, 4, 7]
        exp_height, exp_inorder = 3, [1, 3, 4, 6, 7, 8, 10, 14]
        perfect_n, exp_h, exp_leaves = 63, 5, 32
    q5a_plain = plain_html(t5[0]["question"])
    mformula = re.search(r"f\s*=\s*(.+?)\s+a\s+zapište\s+UDNF", q5a_plain)
    if not mformula:
        fail(f"{label}: cannot parse Task 5a formula from question: {q5a_plain}")
        formula = ""
        vals = []
    else:
        formula = norm(mformula.group(1))
        if cflat(formula) not in test_cf:
            fail(f"{label}: Task 5a formula '{formula}' not printed in test PDF")
        vals = list(formula_table(formula))
    if vals != exp_vals or t5[0]["truth_values"] != vals:
        fail(f"{label}: T5 truth table {t5[0]['truth_values']} vs parsed-formula "
             f"{vals} / {exp_vals} for '{formula}'")
    rows = list(itertools.product((0, 1), repeat=3))
    min_rows = [r for r, v in zip(rows, vals) if v == 1]
    min_set = {tuple(map(str, r)) for r in min_rows}
    if min_set != exp_minterms:
        fail(f"{label}: T5 UDNF minterms {min_set} != {exp_minterms}")
    min_lits = udnf_literals(min_rows)
    a = ans(4, 0)
    seq = ", ".join(map(str, vals))
    if seq not in a:
        fail(f"{label}: T5 key truth values '{seq}' missing: {a}")
    for lit in min_lits:
        if lit not in a:
            fail(f"{label}: T5 key UDNF literal '{lit}' missing")
    if vals:
        require_rendered(4, 0,
                         [seq, "UDNF"] + min_lits
                         + ["".join(map(str, r)) for r in min_rows],
                         f"T5a truth values/UDNF from formula {formula}")
    # BST
    mq = re.search(r"postupně\s+([0-9,\s]+)\.", plain_html(t5[1]["question"]))
    parsed_vals = [int(x) for x in mq.group(1).split(",")] if mq else []
    if parsed_vals != bst_vals or t5[1]["insert_values"] != bst_vals:
        fail(f"{label}: T5 BST insertion values mismatch: {parsed_vals} / {t5[1]['insert_values']}")
    root, left, right, height, inorder = bst_from_values(bst_vals)
    if height != exp_height or inorder != exp_inorder:
        fail(f"{label}: T5 BST computed height {height} inorder {inorder} unexpected")
    ab = ans(4, 1).lower()
    if f"kořen {root}" not in ab or str(height) not in ab:
        fail(f"{label}: T5 BST key missing root {root} / height {height}")
    ino = ", ".join(map(str, exp_inorder))
    if ino not in ab:
        fail(f"{label}: T5 BST key missing inorder '{ino}'")
    if variant == "15":
        if left.get(root) != 3 or right.get(root) != 10 or left.get(3) != 1 or right.get(3) != 5 or left.get(5) != 4:
            fail(f"{label}: T5 BST shape mismatch (test15)")
    elif variant == "16A":
        if left.get(root) != 4 or right.get(root) != 12 or left.get(4) != 2 or right.get(4) != 6 or left.get(6) != 5:
            fail(f"{label}: T5 BST shape mismatch (test16A)")
    else:
        if (left.get(root) != 3 or right.get(root) != 10 or left.get(3) != 1
                or right.get(3) != 6 or left.get(6) != 4 or right.get(6) != 7
                or right.get(10) != 14 or 10 in left):
            fail(f"{label}: T5 BST shape mismatch (test16B)")
    require_rendered(4, 1,
                     [f"Kořen {root}", f"Výška (počet hran) = {height}", ino,
                      f"levý podstrom {left[root]}", f"pravý podstrom {right[root]}"],
                     f"T5b BST root={root} height={height} inorder")
    # perfect tree
    mp = re.search(r"má\s+(\d+)\s+uzlů", plain_html(t5[2]["question"]))
    pn = int(mp.group(1)) if mp else perfect_n
    if pn != perfect_n:
        fail(f"{label}: T5 perfect tree n parsed {pn} != {perfect_n}")
    h = 0
    while (1 << (h + 1)) - 1 < pn:
        h += 1
    leaves = 1 << h
    if (1 << (h + 1)) - 1 != pn or h != exp_h or leaves != exp_leaves:
        fail(f"{label}: T5 perfect tree recomputed h={h}, leaves={leaves}")
    ac = acompact(4, 2)
    if cflat(f"h = {h}") not in ac or str(leaves) not in ac:
        fail(f"{label}: T5 key perfect tree missing h={h} / leaves={leaves}")
    require_rendered(4, 2, [f"h = {h}", str(leaves), str(pn)],
                     f"T5c perfect tree h={h} leaves={leaves}")
    ok(f"{label}: Task 5 logic/BST/tree checks done (parsed formula + rendered key)")

    # ---- Task 6 graph
    graph = TASKS[5]
    if variant == "15":
        start = "F"
        expected_bfs = ["F", "D", "E", "B", "C", "A"]
        expected_dfs = ["F", "D", "B", "A", "C", "E"]
        expected_dist = {"F": 0, "E": 3, "D": 5, "C": 8, "B": 9, "A": 10}
        expected_pred = {"E": "F", "D": "E", "C": "D", "B": "C", "A": "C"}
        expected_m, expected_cost = 10, 11
    elif variant == "16A":
        start = "E"
        expected_bfs = ["E", "B", "C", "D", "A"]
        expected_dfs = ["E", "B", "A", "C", "D"]
        expected_dist = {"E": 0, "D": 4, "B": 8, "C": 9, "A": 10}
        expected_pred = {"D": "E", "B": "E", "C": "E", "A": "B"}
        expected_m, expected_cost = 8, 14
    else:
        start = "D"
        expected_bfs = ["D", "B", "C", "E", "F", "A"]
        expected_dfs = ["D", "B", "A", "C", "E", "F"]
        expected_dist = {"D": 0, "C": 1, "F": 2, "B": 3, "E": 5, "A": 6}
        expected_pred = {"C": "D", "F": "D", "B": "C", "E": "F", "A": "C"}
        expected_m, expected_cost = 9, 12
    item_a_plain = plain_html(graph["items"][0]["question"])
    mstart = re.search(r"z vrcholu\s+([A-Z])", item_a_plain)
    if not mstart or mstart.group(1) != start:
        fail(f"{label}: graph start vertex parsed {mstart.group(1) if mstart else None} != {start}")
    mstart_b = re.search(r"z vrcholu\s+([A-Z])", plain_html(graph["items"][1]["question"]))
    if not mstart_b or mstart_b.group(1) != start:
        fail(f"{label}: Dijkstra start vertex mismatch")
    try:
        check_graph_struct(
            graph["vertices"], graph["edges"], expected_m, expected_cost,
            expected_bfs=expected_bfs, expected_dfs=expected_dfs,
            expected_dist=expected_dist, expected_pred=expected_pred,
            start=start, answer_html=graph["items"][0]["answer"],
            label=label + " BFS/DFS", check_bfs=True)
        check_graph_struct(
            graph["vertices"], graph["edges"], expected_m, expected_cost,
            expected_dist=expected_dist, expected_pred=expected_pred,
            start=start, answer_html=graph["items"][1]["answer"],
            label=label + " Dijkstra", check_dijkstra=True)
        check_graph_struct(
            graph["vertices"], graph["edges"], expected_m, expected_cost,
            start=start, answer_html=graph["items"][2]["answer"],
            label=label + " MST", check_mst=True)
    except AssertionError as exc:
        fail(str(exc))
    # Independent Kruskal edge-set recomputation and rendered key checks.
    grey = {v: v for v in graph["vertices"]}
    def gfind(x):
        while grey[x] != x:
            grey[x] = grey[grey[x]]
            x = grey[x]
        return x
    mst_edges = []
    for a, b, w in sorted(graph["edges"], key=lambda e: (e[2], min(e[0], e[1]), max(e[0], e[1]))):
        ra, rb = gfind(a), gfind(b)
        if ra != rb:
            grey[ra] = rb
            mst_edges.append((min(a, b), max(a, b), w))
    if len(mst_edges) != len(graph["vertices"]) - 1 or sum(w for _, _, w in mst_edges) != expected_cost:
        fail(f"{label}: independent Kruskal MST mismatch: {mst_edges}")
    require_rendered(5, 0,
                     [f"BFS: {', '.join(expected_bfs)}",
                      f"DFS: {', '.join(expected_dfs)}"],
                     f"T6a BFS/DFS orders {expected_bfs}/{expected_dfs}")
    require_rendered(5, 1,
                     [f"{v} = {d}" for v, d in expected_dist.items()]
                     + [f"{v} ← {p}" for v, p in expected_pred.items()],
                     "T6b Dijkstra distances/predecessors")
    mst_needles = [f"{a}-{b} ({w})" for a, b, w in mst_edges] + [f"cena", str(expected_cost)]
    require_rendered(5, 2, mst_needles, f"T6c MST edges/cost {expected_cost}")
    ok(f"{label}: Task 6 graph BFS/DFS/Dijkstra/MST checks done (builder + rendered key)")

    # ---- Task 7 topic items
    t7 = TASKS[6]
    if variant == "15":
        # a) Huffman 17
        freqs = t7["frequencies"]
        cost = huffman_cost(freqs)
        if cost != 17:
            fail(f"{label}: Huffman recomputed cost {cost} != 17")
        ans_a = ans(6, 0)
        codes_found = dict(re.findall(r"([A-D])\s*\(\d+\)\s*s kódem\s*([01]+)", ans_a))
        if set(codes_found) != {s for s, _ in freqs}:
            fail(f"{label}: Huffman codes not parsed from key: {codes_found}")
        else:
            if not prefix_free(codes_found.values()):
                fail(f"{label}: Huffman key codes not prefix-free")
            kraft = sum(2 ** (-len(c)) for c in codes_found.values())
            if abs(kraft - 1.0) > 1e-9:
                fail(f"{label}: Huffman key codes Kraft sum {kraft} != 1")
            calc_cost = sum(freq * len(codes_found[s]) for s, freq in freqs)
            if calc_cost != cost:
                fail(f"{label}: Huffman keyed code cost {calc_cost} != {cost}")
            if codes_found != {"A": "0", "B": "10", "C": "110", "D": "111"}:
                fail(f"{label}: Huffman key codes {codes_found} differ from blueprint")
        if cflat(f"{cost} bitů") not in acompact(6, 0):
            fail(f"{label}: Task 7a key missing total cost {cost} bitů")
        if set(codes_found) == {s for s, _ in freqs}:
            codexpr = " + ".join(f"{freq}·{len(codes_found[s])}" for s, freq in freqs)
            require_rendered(6, 0,
                             [f"{s} ({freq}) s kódem {codes_found[s]}"
                              for s, freq in freqs]
                             + [codexpr, f"{cost} bitů"],
                             f"T7a Huffman codes/cost {cost}")
        # b) grammar S -> aSb | eps
        g = ans(6, 1)
        if "aaabbb" not in g or "L = {a" not in plain_html(g):
            fail(f"{label}: Task 7b key grammar derivation/language missing")
        deriv = "S ⇒ aSb ⇒ aaSbb ⇒ aaaSbbb ⇒ aaabbb"
        require_rendered(6, 1, [deriv, "L = {", "ε"],
                         "T7b left-recursion derivation/language")
        # c) RSA 5,11,3
        q = plain_html(t7["items"][2]["question"])
        mrsa = re.search(r"p\s*=\s*(\d+),\s*q\s*=\s*(\d+),\s*e\s*=\s*(\d+)", q)
        if not mrsa:
            fail(f"{label}: cannot parse RSA inputs from {q}")
        else:
            p, qq, e = map(int, mrsa.groups())
            n, phi = p * qq, (p - 1) * (qq - 1)
            d = pow(e, -1, phi)
            if not (is_prime(p) and is_prime(qq)) or (n, phi, d) != (55, 40, 27):
                fail(f"{label}: RSA recomputed {(n, phi, d)} != (55,40,27)")
            if (e * d) % phi != 1:
                fail(f"{label}: RSA e*d mod phi != 1")
            ans_rsa = ans(6, 2)
            mn = re.search(r"n\s*=\s*p·q\s*=\s*\d+·\d+\s*=\s*(\d+)", ans_rsa)
            mphi = re.search(r"φ\(n\)\s*=\s*\(p - 1\)\(q - 1\)\s*=\s*\d+·\d+\s*=\s*(\d+)", ans_rsa)
            md = re.search(r"d\s*=\s*(\d+)", ans_rsa)
            if not mn or int(mn.group(1)) != n:
                fail(f"{label}: RSA key n mismatch: {ans_rsa}")
            if not mphi or int(mphi.group(1)) != phi:
                fail(f"{label}: RSA key phi mismatch: {ans_rsa}")
            if not md or int(md.group(1)) != d:
                fail(f"{label}: RSA key d mismatch: {ans_rsa}")
            require_rendered(6, 2,
                             [f"n = p·q = {p}·{qq} = {n}",
                              f"(p - 1)(q - 1) = {p - 1}·{qq - 1} = {phi}",
                              f"d = {d}",
                              f"{e}·{d} = {e * d} ≡ 1 (mod {phi})"],
                             f"T7c RSA n={n} phi={phi} d={d}")
        # d) Aho-Corasick {a, ab, bc} on abc, not guide examples
        qa = plain_html(t7["items"][3]["question"])
        mpats = re.search(r"vzory\s*\{([^}]+)\}", qa)
        mtext = re.search(r"textu\s+([a-z]+)", qa)
        pats = [x.strip() for x in mpats.group(1).split(",")] if mpats else []
        text = mtext.group(1) if mtext else ""
        if pats != ["a", "ab", "bc"] or text != "abc":
            fail(f"{label}: Aho inputs parsed {pats} / {text} != [a, ab, bc]/abc")
        guide_pats = [["on", "ono", "oni", "nic"], ["he", "she", "his", "hers"]]
        if pats in guide_pats or text in ("ononic", "ushers"):
            fail(f"{label}: Aho task copied from guide example")
        matches, _, _, _ = aho_matches(pats, text)
        if matches != [(0, "a"), (1, "ab"), (2, "bc")]:
            fail(f"{label}: Aho recomputed matches {matches}")
        ans_aho = acompact(6, 3)
        for pos, pat in [("0", "a"), ("1", "ab"), ("2", "bc")]:
            if cflat(f"pozice {pos}: {pat}") not in ans_aho:
                fail(f"{label}: Aho key missing 'Pozice {pos}: {pat}'")
        if "selhávac" not in ans_aho and "failure" not in ans_aho:
            fail(f"{label}: Aho key missing failure-transition explanation")
        require_rendered(6, 3,
                         ["pozice 0: a", "pozice 1: ab", "pozice 2: bc",
                          "selhávací", "stav ab", "stav b"],
                         "T7d Aho occurrences/failure transition")
        # e) NP-complete
        qnp = plain_html(t7["items"][4]["question"])
        ans_np = ans(6, 4)
        if "np-úplný" not in norm(qnp).lower():
            fail(f"{label}: Task 7e question missing NP-úplný wording")
        if "np" not in ans_np.lower() or "polynomi" not in ans_np.lower():
            fail(f"{label}: Task 7e key missing NP/polynomial definition")
        if not any(ex in ans_np.lower() for ex in ("sat", "klika", "obarvení", "hamiltonovsk")):
            fail(f"{label}: Task 7e key missing NP-complete example")
        require_rendered(6, 4, ["NP-úplný", "polynomiálním čase", "SAT"],
                         "T7e NP-complete definition/example")
    elif variant == "16A":
        # a) Huffman 21 with 3 b
        freqs = t7["frequencies"]
        cost = huffman_cost(freqs)
        if cost != 21:
            fail(f"{label}: Huffman recomputed cost {cost} != 21")
        ans_a = ans(6, 0)
        codes_found = dict(re.findall(r"([A-D])\s*\(\d+\)\s*s kódem\s*([01]+)", ans_a))
        if set(codes_found) != {s for s, _ in freqs}:
            fail(f"{label}: Huffman codes not parsed from key: {codes_found}")
        else:
            if not prefix_free(codes_found.values()):
                fail(f"{label}: Huffman key codes not prefix-free")
            kraft = sum(2 ** (-len(c)) for c in codes_found.values())
            if abs(kraft - 1.0) > 1e-9:
                fail(f"{label}: Huffman key codes Kraft sum {kraft} != 1")
            calc_cost = sum(freq * len(codes_found[s]) for s, freq in freqs)
            if calc_cost != cost:
                fail(f"{label}: Huffman keyed code cost {calc_cost} != {cost}")
            if codes_found != {"A": "0", "B": "10", "C": "110", "D": "111"}:
                fail(f"{label}: Huffman key codes {codes_found} differ from blueprint")
        if cflat(f"{cost} bitů") not in acompact(6, 0):
            fail(f"{label}: Task 7a key missing total cost {cost} bitů")
        if set(codes_found) == {s for s, _ in freqs}:
            codexpr = " + ".join(f"{freq}·{len(codes_found[s])}" for s, freq in freqs)
            require_rendered(6, 0,
                             [f"{s} ({freq}) s kódem {codes_found[s]}"
                              for s, freq in freqs]
                             + [codexpr, f"{cost} bitů"],
                             f"T7a Huffman codes/cost {cost}")
        # b) left recursion removal A -> A + b | b
        qg = plain_html(t7["items"][1]["question"])
        if "A → A + b | b" not in norm(qg):
            fail(f"{label}: Task 7b question grammar unexpected: {qg}")
        ag = ans(6, 2 - 1)
        mprod_a = re.search(r"A\s*→\s*b\s*([A-Za-z]+'?)", ag)
        ok_grammar = False
        if mprod_a:
            helper = mprod_a.group(1)
            pat_helper = (r"%s\s*→\s*\+\s*b\s*%s\s*\|\s*ε"
                          % (re.escape(helper), re.escape(helper)))
            if re.search(pat_helper, ag):
                ok_grammar = True
                require_rendered(6, 1,
                                 [f"A → b {helper}",
                                  f"{helper} → + b {helper} | ε", "ε"],
                                 "T7b left-recursion removal grammar")
        if not ok_grammar:
            fail(f"{label}: Task 7b key left-recursion removal invalid: {ag}")
        # c) RSA 3,11,3
        q = plain_html(t7["items"][2]["question"])
        mrsa = re.search(r"p\s*=\s*(\d+),\s*q\s*=\s*(\d+),\s*e\s*=\s*(\d+)", q)
        if not mrsa:
            fail(f"{label}: cannot parse RSA inputs from {q}")
        else:
            p, qq, e = map(int, mrsa.groups())
            n, phi = p * qq, (p - 1) * (qq - 1)
            d = pow(e, -1, phi)
            if not (is_prime(p) and is_prime(qq)) or (n, phi, d) != (33, 20, 7):
                fail(f"{label}: RSA recomputed {(n, phi, d)} != (33,20,7)")
            if (e * d) % phi != 1:
                fail(f"{label}: RSA e*d mod phi != 1")
            ans_rsa = ans(6, 2)
            mn = re.search(r"n\s*=\s*p·q\s*=\s*\d+·\d+\s*=\s*(\d+)", ans_rsa)
            mphi = re.search(r"φ\(n\)\s*=\s*\(p - 1\)\(q - 1\)\s*=\s*\d+·\d+\s*=\s*(\d+)", ans_rsa)
            md = re.search(r"d\s*=\s*(\d+)", ans_rsa)
            if not mn or int(mn.group(1)) != n:
                fail(f"{label}: RSA key n mismatch: {ans_rsa}")
            if not mphi or int(mphi.group(1)) != phi:
                fail(f"{label}: RSA key phi mismatch: {ans_rsa}")
            if not md or int(md.group(1)) != d:
                fail(f"{label}: RSA key d mismatch: {ans_rsa}")
            require_rendered(6, 2,
                             [f"n = p·q = {p}·{qq} = {n}",
                              f"(p - 1)(q - 1) = {p - 1}·{qq - 1} = {phi}",
                              f"d = {d}",
                              f"{e}·{d} = {e * d} ≡ 1 (mod {phi})"],
                             f"T7c RSA n={n} phi={phi} d={d}")
        # d) dynamic array amortization
        ans_dyn = ans(6, 3)
        for token in ("O(1)", "O(n)", "amortizovan"):
            if token.lower() not in ans_dyn.lower():
                fail(f"{label}: Task 7d key missing '{token}'")
        if not any(w in ans_dyn.lower() for w in ("dvojnásobek", "geometric", "kapacit")):
            fail(f"{label}: Task 7d key missing geometric growth reasoning")
        require_rendered(6, 3,
                         ["geometricky", "dvojnásobek", "O(log n)", "O(n)",
                          "O(1) amortizovaně", "zkopírují všechny stávající prvky"],
                         "T7d dynamic array amortization/copying")
    else:
        # a) Huffman freqs A5 B4 C3 D2 E1, cost 33, lengths 2/2/2/3/3
        freqs = list(t7["frequencies"])
        if dict(freqs) != {"A": 5, "B": 4, "C": 3, "D": 2, "E": 1}:
            fail(f"{label}: T7a B frequencies unexpected: {freqs}")
        cost = huffman_cost(freqs)
        if cost != 33:
            fail(f"{label}: T7a B Huffman recomputed cost {cost} != 33")
        ans_a = ans(6, 0)
        codes_found = dict(re.findall(r"([A-E])\s*\(\d+\)\s*s kódem\s*([01]+)", ans_a))
        expected_codes = {"A": "11", "B": "10", "C": "00", "D": "010", "E": "011"}
        expected_lengths = {"A": 2, "B": 2, "C": 2, "D": 3, "E": 3}
        if set(codes_found) != {s for s, _ in freqs}:
            fail(f"{label}: T7a B Huffman codes not parsed from key: {codes_found}")
        else:
            if not prefix_free(codes_found.values()):
                fail(f"{label}: T7a B Huffman key codes not prefix-free")
            kraft = sum(2 ** (-len(c)) for c in codes_found.values())
            if abs(kraft - 1.0) > 1e-9:
                fail(f"{label}: T7a B Huffman Kraft sum {kraft} != 1")
            calc_cost = sum(freq * len(codes_found[s]) for s, freq in freqs)
            if calc_cost != cost:
                fail(f"{label}: T7a B Huffman keyed code cost {calc_cost} != {cost}")
            lengths = {s: len(c) for s, c in codes_found.items()}
            if lengths != expected_lengths:
                fail(f"{label}: T7a B Huffman lengths {lengths} != {expected_lengths}")
            if codes_found != expected_codes:
                fail(f"{label}: T7a B Huffman key codes {codes_found} != {expected_codes}")
            # Mirroring children at any internal node gives another optimal code
            # with identical lengths/cost; verify the length profile is Huffman-optimal.
            if cost >= 45:
                fail(f"{label}: T7a B Huffman cost {cost} not better than fixed 45")
            if sum(freq * expected_lengths[s] for s, freq in freqs) != cost:
                fail(f"{label}: T7a B Huffman blueprint length cost mismatch")
        if cflat(f"{cost} bitů") not in acompact(6, 0):
            fail(f"{label}: T7a B key missing total cost {cost} bitů")
        if set(codes_found) == {s for s, _ in freqs}:
            codexpr = " + ".join(f"{freq}·{len(codes_found[s])}" for s, freq in freqs)
            require_rendered(6, 0,
                             [f"{s} ({freq}) s kódem {codes_found[s]}"
                              for s, freq in freqs]
                             + [codexpr, f"{cost} bitů", "optimální", "záměnou",
                                "45 bitů", "prefixový"],
                             f"T7a B Huffman codes/cost {cost}")
        for token in ("přijměte záměny synů", "optimální kódy s délkami A, B, C = 2 a D, E = 3"):
            if cflat(token) not in key_cf:
                fail(f"{label}: T7a B key missing rubric condition '{token}'")
        # b) grammar S -> S a | S b | c, remove left recursion => c(a|b)*
        qg = plain_html(t7["items"][1]["question"])
        if "S → S a | S b | c" not in norm(qg):
            fail(f"{label}: T7b B question grammar unexpected: {qg}")
        if "levou rekurzi" not in qg.lower() or "ekvivalentní" not in qg.lower():
            fail(f"{label}: T7b B question missing left-recursion/equivalence wording")
        ag = ans(6, 1)
        rules = parse_answer_grammar(ag)
        if "S" not in rules or not rules["S"]:
            fail(f"{label}: T7b B key grammar not parsed: {rules} from {ag}")
        else:
            if grammar_left_recursive(rules):
                fail(f"{label}: T7b B key grammar still left-recursive: {rules}")
            try:
                generated = grammar_strings(rules, "S", max_len=6)
            except RuntimeError as exc:
                fail(f"{label}: T7b B grammar enumeration failed: {exc}")
                generated = set()
            expected_lang = {"c" + "".join(t)
                             for L in range(0, 6)
                             for t in itertools.product("ab", repeat=L)}
            if generated != expected_lang:
                fail(f"{label}: T7b B grammar language mismatch: "
                     f"missing={sorted(expected_lang - generated)[:8]} "
                     f"extra={sorted(generated - expected_lang)[:8]}")
            if "" in generated or "cc" in generated or "c" not in generated or "ca" not in generated:
                fail(f"{label}: T7b B grammar recognizes wrong strings")
        canonical = ("S' → a S' | b S' | ε" in norm(ag)
                     or "S → c | c T" in norm(ag))
        if not canonical or "S → c" not in norm(ag):
            fail(f"{label}: T7b B key missing canonical/equivalent grammar")
        require_rendered(6, 1, ["S → c", "ε", "ekvivalentní"],
                         "T7b B left-recursion removal grammar")
        # c) RSA p=7, q=11, e=7 -> n=77, phi=60, d=43
        q = plain_html(t7["items"][2]["question"])
        mrsa = re.search(r"p\s*=\s*(\d+),\s*q\s*=\s*(\d+),\s*e\s*=\s*(\d+)", q)
        if not mrsa:
            fail(f"{label}: cannot parse RSA inputs from {q}")
        else:
            p, qq, e = map(int, mrsa.groups())
            n, phi = p * qq, (p - 1) * (qq - 1)
            d = pow(e, -1, phi)
            if not (is_prime(p) and is_prime(qq)) or (p, qq, e) != (7, 11, 7):
                fail(f"{label}: RSA B inputs unexpected {(p, qq, e)}")
            if not (is_prime(p) and is_prime(qq)) or (n, phi, d) != (77, 60, 43):
                fail(f"{label}: RSA B recomputed {(n, phi, d)} != (77,60,43)")
            if (e * d) % phi != 1 or (7 * 43) % 60 != 1:
                fail(f"{label}: RSA B e*d mod phi != 1")
            ans_rsa = ans(6, 2)
            mn = re.search(r"n\s*=\s*p·q\s*=\s*\d+·\d+\s*=\s*(\d+)", ans_rsa)
            mphi = re.search(r"φ\(n\)\s*=\s*\(p - 1\)\(q - 1\)\s*=\s*\d+·\d+\s*=\s*(\d+)", ans_rsa)
            md = re.search(r"d\s*=\s*(\d+)", ans_rsa)
            if not mn or int(mn.group(1)) != n:
                fail(f"{label}: RSA B key n mismatch: {ans_rsa}")
            if not mphi or int(mphi.group(1)) != phi:
                fail(f"{label}: RSA B key phi mismatch: {ans_rsa}")
            if not md or int(md.group(1)) != d:
                fail(f"{label}: RSA B key d mismatch: {ans_rsa}")
            require_rendered(6, 2,
                             [f"n = p·q = {p}·{qq} = {n}",
                              f"(p - 1)(q - 1) = {p - 1}·{qq - 1} = {phi}",
                              f"d = {d}",
                              f"{e}·{d} = {e * d} ≡ 1 (mod {phi})"],
                             f"T7c B RSA n={n} phi={phi} d={d}")
        # d) hashing: separate chaining vs open addressing, 5 ruled lines
        qd = plain_html(t7["items"][3]["question"])
        for needle in ("odděleným řetězením", "otevřeným adresováním",
                       "výhodu", "nevýhodu", "kolizí"):
            if needle not in qd.lower():
                fail(f"{label}: T7d B question missing '{needle}': {qd}")
        if t7["items"][3].get("line_count") != 5:
            fail(f"{label}: T7d B builder line_count != 5")
        ans_d = ans(6, 3)
        for token in ("řetěz", "sondovací", "Výhoda řetězení",
                      "Nevýhoda řetězení", "Výhoda otevřeného adresování",
                      "Nevýhoda otevřeného adresování"):
            if token.lower() not in ans_d.lower():
                fail(f"{label}: T7d B key answer missing '{token}'")
        require_rendered(6, 3,
                         ["Oddělené řetězení", "otevřené adresování",
                          "Výhoda řetězení", "Nevýhoda řetězení",
                          "Výhoda otevřeného adresování",
                          "Nevýhoda otevřeného adresování",
                          "tombstone", "clustering", "O(n)"],
                         "T7d B hashing definitions/advantages/disadvantages")
    ok(f"{label}: Task 7 checks done (variant {variant}, builder + rendered key)")


def find_boxes(doc):
    """Detect rectangles drawn as ruled answer boxes via border lines."""
    boxes = []
    for pno, page in enumerate(doc):
        horiz = []
        vert = []
        for dr in page.get_drawings():
            r = dr["rect"]
            wmm, hmm = r.width / mm, r.height / mm
            items = [it[0] for it in dr["items"]]
            if abs(hmm) <= 0.2 and 160 <= wmm <= 178 and items == ["l"]:
                horiz.append((r.x0, r.y0, r.x1, appr(r.y1)))
            elif abs(wmm) <= 0.2 and 20 <= hmm <= 220 and items == ["l"]:
                vert.append((r.x0, r.y0, appr(r.y1), hmm))
        # pair vertical borders
        used = set()
        for i in range(len(vert)):
            for j in range(i + 1, len(vert)):
                x1, y0a, y1a, h1 = vert[i]
                x2, y0b, y1b, h2 = vert[j]
                if i in used or j in used:
                    continue
                if abs(x1 - x2) / mm < 160 or abs(x1 - x2) / mm > 180:
                    continue
                if abs(y0a - y0b) > 1.0 or abs(y1a - y1b) > 1.0 or abs(h1 - h2) > 0.5:
                    continue
                y0, y1 = min(y0a, y0b), max(y1a, y1b)
                xl, xr = min(x1, x2), max(x1, x2)
                # top and bottom horizontal border segments required
                top = any(abs(hy - y0) <= 1.0 and hx0 <= xl + 1.5 and hx1 >= xr - 1.5
                          for hx0, hy, hx1, _ in horiz)
                bot = any(abs(hy - y1) <= 1.0 and hx0 <= xl + 1.5 and hx1 >= xr - 1.5
                          for hx0, hy, hx1, _ in horiz)
                if top and bot:
                    used.add(i)
                    used.add(j)
                    boxes.append({
                        "page": pno + 1,
                        "x0": xl, "y0": y0, "x1": xr, "y1": y1,
                        "w_mm": (xr - xl) / mm, "h_mm": hmm_join(y0, y1),
                        "single": True,
                    })
    return boxes


def appr(v):
    return round(v, 2)


def hmm_join(y0, y1):
    return (y1 - y0) / mm


def check_geometry(test, doc, key_doc):
    label = test["label"]
    variant = test["variant"]
    pages = doc.page_count
    key_pages = key_doc.page_count
    allowed_test = (5, 7)
    allowed_key = (2, 5)
    if not (allowed_test[0] <= pages <= allowed_test[1]):
        fail(f"{label}: test has {pages} pages, allowed 5-7")
    else:
        ok(f"{label}: test page count {pages} (allowed 5-7, target 6-7)")
    if not (allowed_key[0] <= key_pages <= allowed_key[1]):
        fail(f"{label}: key has {key_pages} pages, allowed 2-5")
    else:
        ok(f"{label}: key page count {key_pages} (allowed 2-5, target 3-4)")
    if pages not in (6, 7):
        NOTES.append(f"{label}: test page count {pages} outside target 6-7")
    if key_pages not in (3, 4):
        NOTES.append(f"{label}: key page count {key_pages} outside target 3-4")

    for kind, d in (("test", doc), ("key", key_doc)):
        for pno, page in enumerate(d):
            txt = strip_footer_lines(page.get_text())
            nonspace = len(re.sub(r"\s+", "", txt))
            n_draw = len(page.get_drawings())
            if nonspace < 40 and n_draw < 8:
                fail(f"{label}: {kind} page {pno+1} looks blank (text {nonspace} chars, {n_draw} drawings)")
            # text margins and page bounds
            for span in pdf_spans(page):
                r = fitz.Rect(span["bbox"])
                st = span["text"].strip()
                is_footer = (r.y0 > 800 or st == "4EK153 – Teoretické základy informatiky"
                             or re.fullmatch(r"strana \d+ / \d+", st))
                if not is_footer:
                    if (r.x0 < MARGIN_L - 2 or r.x1 > PAGE_W - MARGIN_R + 2
                            or r.y0 < MARGIN_T - 3 or r.y1 > PAGE_H - MARGIN_B + 3):
                        fail(f"{label}: {kind} page {pno+1} span outside margins: "
                             f"'{st[:30]}' bbox={tuple(round(v, 1) for v in r)}")
                if r.x0 < -1 or r.y0 < -1 or r.x1 > PAGE_W + 1 or r.y1 > PAGE_H + 1:
                    fail(f"{label}: {kind} page {pno+1} text clipped by page: '{st[:30]}'")
            # severe overlapping spans
            spans = pdf_spans(page)
            rects = []
            for span in spans:
                r = fitz.Rect(span["bbox"])
                if r.y0 > 800:
                    continue
                rects.append((span, r))
            for i in range(len(rects)):
                s1, r1 = rects[i]
                for j in range(i + 1, len(rects)):
                    s2, r2 = rects[j]
                    inter = r1 & r2
                    if inter.width > 2.5 and inter.height > 2.5 and inter.get_area() > 8:
                        fail(f"{label}: {kind} page {pno+1} overlapping text "
                             f"'{s1['text'][:25]}' / '{s2['text'][:25]}'")
    ok(f"{label}: nonblank pages, margins and overlap checks done")

    # drawing boxes
    boxes = find_boxes(doc)
    for b in boxes:
        if b["w_mm"] < 166 or b["w_mm"] > 173:
            fail(f"{label}: box width {b['w_mm']:.1f} mm outside expected ~169.8 mm")
        if (b["x0"] < MARGIN_L - 2 or b["x1"] > PAGE_W - MARGIN_R + 2
                or b["y0"] < MARGIN_T - 3 or b["y1"] > PAGE_H - MARGIN_B + 3):
            fail(f"{label}: box page {b['page']} outside margins/clipped")
    # Locate task headings by content, never by hardcoded page numbers.
    TASKS = test["module"].TASKS
    task_pages = {}
    for tnum, task in enumerate(TASKS, 1):
        needle = cflat(f"Úloha {tnum} - {task['title']}")
        hit = [i + 1 for i in range(pages) if needle in cflat(doc[i].get_text())]
        if not hit:
            fail(f"{label}: heading for Task {tnum} not found in rendered PDF")
        else:
            task_pages[tnum] = hit[0]
    # Page breaks / keep-together before Tasks 4,5,6,7: each heading must start
    # a page, but the absolute page number is intentionally not fixed.
    for tnum in (4, 5, 6, 7):
        if tnum not in task_pages:
            continue
        pno = task_pages[tnum]
        t_task = TASKS[tnum - 1]
        ptxt = doc[pno - 1].get_text()
        lines = [l.strip() for l in ptxt.splitlines() if l.strip()]
        head_line = f"Úloha {tnum} — {t_task['title']} ({t_task['points']} b)"
        if norm(head_line) not in norm(" ".join(lines[:5])):
            fail(f"{label}: Task {tnum} heading is not at top of page {pno} "
                 f"(missing page break before Task {tnum})")

    big100 = [b for b in boxes if 97 <= b["h_mm"] <= 103]
    big188 = [b for b in boxes if 185 <= b["h_mm"] <= 191]
    if len(big100) != 2:
        fail(f"{label}: expected BST (~100 mm) and Huffman (~100 mm) boxes, found "
             f"{len(big100)} ({[(round(b['h_mm'],1), b['page']) for b in big100]})")
    if len(big188) != 1:
        fail(f"{label}: expected one Task 4 (~188 mm) box, found {len(big188)} "
             f"({[(round(b['h_mm'],1), b['page']) for b in big188]})")

    # Task 3: code box and all four prompts must share the Task 3 page.
    p3 = task_pages.get(3)
    if p3:
        page = doc[p3 - 1]
        ptxt = cflat(page.get_text())
        code_boxes = [b for b in boxes if b["page"] == p3 and b["h_mm"] <= 90]
        if not code_boxes:
            fail(f"{label}: Task 3 code box not found on Task 3 page {p3}")
        else:
            ok(f"{label}: Task 3 code box ({code_boxes[0]['h_mm']:.1f} mm) on page {p3} with heading")
        code_sig = {"15": "deff(a,b):", "16A": "defuprav(a,i):",
                    "16B": "deff(a,x):"}[variant]
        if code_sig not in ptxt:
            fail(f"{label}: Task 3 code text {code_sig} not on Task 3 page {p3}")
        for it in TASKS[2]["items"]:
            q = cflat(plain_html(it["question"]))
            if q not in ptxt:
                fail(f"{label}: Task 3 item {it['label']} not on code-box page {p3}")

    # Task 4: ~188 mm answer box must share the page with the Task 4 prompt,
    # label and complexity lines (page number determined from the heading).
    p4 = task_pages.get(4)
    for b in big188:
        ptxt = cflat(doc[b["page"] - 1].get_text())
        if p4 and b["page"] != p4:
            fail(f"{label}: Task 4 188 mm box on page {b['page']} but Task 4 heading on page {p4}")
        if "sempišteřešení" not in ptxt:
            fail(f"{label}: Task 4 box label not on same page as 188 mm box")
        func_name = {"15": "chybejici", "16A": "nejvetsi_rozdil",
                     "16B": "pocet_pari"}[variant]
        if "napištefunkci" not in ptxt or func_name not in ptxt:
            fail(f"{label}: Task 4 prompt not on same page as 188 mm box")
        if "příklady" not in ptxt:
            fail(f"{label}: Task 4 examples not on same page as 188 mm box")
        if "časovásložitost" not in ptxt or "paměťovásložitost" not in ptxt:
            fail(f"{label}: Task 4 complexity lines not on same page as 188 mm box")
        else:
            ok(f"{label}: Task 4 box {b['h_mm']:.1f} mm on page {b['page']} with prompt/examples/complexity lines")

    # Tasks 5 and 7: assign each ~100 mm box to its task by the rendered
    # prompt on the same page, then verify task prompt/content is not split.
    bst_boxes = []
    huff_boxes = []
    for b in big100:
        ptxt = cflat(doc[b["page"] - 1].get_text())
        is_bst = "doprázdnéhobst" in ptxt
        is_huff = "sestrojtehuffmanůvstrom" in ptxt
        if is_bst and is_huff:
            fail(f"{label}: page {b['page']} contains both BST and Huffman prompts")
        elif is_bst:
            if "nakresletevýslednýstrom" not in ptxt:
                fail(f"{label}: BST drawing prompt not on same page as its 100 mm box")
            bst_boxes.append(b)
        elif is_huff:
            if "frekvence" not in ptxt or "celkembitů" not in ptxt:
                fail(f"{label}: Huffman prompt/table not on same page as its 100 mm box")
            huff_boxes.append(b)
        else:
            fail(f"{label}: 100 mm box on page {b['page']} has no BST/Huffman prompt on that page")
    if len(bst_boxes) != 1:
        fail(f"{label}: expected one ~100 mm BST box with prompt, found {len(bst_boxes)}")
    else:
        b = bst_boxes[0]
        p5 = task_pages.get(5)
        if p5 and b["page"] != p5:
            fail(f"{label}: BST 100 mm box on page {b['page']} but Task 5 heading on page {p5}")
        ptxt = cflat(doc[b["page"] - 1].get_text())
        if "doplňtepravdivostnítabulku" not in ptxt or "udnf:" not in ptxt:
            fail(f"{label}: truth table prompt not on BST box page {b['page']}")
        if "výška(počethran):" not in ptxt or "dokonalýbinárnístrom" not in ptxt:
            fail(f"{label}: Task 5 answers/perfect-tree part not on BST box page {b['page']}")
        for it in TASKS[4]["items"]:
            if cflat(plain_html(it["question"])) not in ptxt:
                fail(f"{label}: Task 5 item {it['label']} not on BST box page {b['page']}")
        # all three Task 5 items same page => truth table not split from its parts
        ok(f"{label}: BST box {b['h_mm']:.1f} mm on page {b['page']} with all Task 5 content")
    if len(huff_boxes) != 1:
        fail(f"{label}: expected one ~100 mm Huffman box with prompt, found {len(huff_boxes)}")
    else:
        b = huff_boxes[0]
        p7 = task_pages.get(7)
        if p7 and b["page"] != p7:
            fail(f"{label}: Huffman 100 mm box on page {b['page']} but Task 7 heading on page {p7}")
        ptxt = cflat(doc[b["page"] - 1].get_text())
        if "symbol" not in ptxt or "frekvence" not in ptxt or "celkembitů:" not in ptxt:
            fail(f"{label}: Huffman code table not on Huffman box page {b['page']}")
        for it in TASKS[6]["items"]:
            if cflat(plain_html(it["question"])) not in ptxt:
                fail(f"{label}: Task 7 item {it['label']} not on Huffman box page {b['page']}")
        ok(f"{label}: Huffman box {b['h_mm']:.1f} mm on page {b['page']} with all Task 7 content")

    # Task 6: entire weighted edge table, conventions and all prompts must stay
    # on the Task 6 page (no split graph table / clipped answer area).
    p6 = task_pages.get(6)
    if p6:
        page = doc[p6 - 1]
        ptxt = cflat(page.get_text())
        graph = TASKS[5]
        expected_rows = {tuple(sorted((a, bb))) + (w,)
                         for a, bb, w in graph["edges"]}
        page_rows = parse_edge_table([page])
        if page_rows != expected_rows:
            fail(f"{label}: Task 6 page {p6} edge table rows {sorted(page_rows)} "
                 f"!= expected {sorted(expected_rows)} (table split or missing weights)")
        if "hrana" not in ptxt or "váha" not in ptxt:
            fail(f"{label}: Task 6 table headers not on Task 6 page {p6}")
        if "sousedyvrcholůzpracovávejtevabecednímpořadí" not in ptxt:
            fail(f"{label}: Task 6 graph conventions not on Task 6 page {p6}")
        if "bfs:" not in ptxt or "dfs:" not in ptxt:
            fail(f"{label}: Task 6 BFS/DFS answer labels not on Task 6 page {p6}")
        for it in graph["items"]:
            if cflat(plain_html(it["question"])) not in ptxt:
                fail(f"{label}: Task 6 item {it['label']} not on graph page {p6}")
        else:
            ok(f"{label}: Task 6 weighted table + conventions + all prompts on page {p6}")
    if variant == "16B":
        p7 = task_pages.get(7)
        if p7:
            page = doc[p7 - 1]
            qblock = [b for b in page.get_text("blocks") if "Vysvětlete rozdíl" in b[4]]
            if not qblock:
                fail(f"{label}: Task 7d question block not found on page {p7}")
            else:
                qy1 = max(b[3] for b in qblock)
                ys = []
                for dr in page.get_drawings():
                    types = [i[0] for i in dr["items"]]
                    r = dr["rect"]
                    if (types == ["l"] and abs(r.height) <= 0.6
                            and r.width / mm >= 150 and r.y0 >= qy1 - 2
                            and r.y0 < page.rect.height - 50):
                        ys.append(round(r.y0, 1))
                uniq = sorted(set(ys))
                if len(uniq) != 5:
                    fail(f"{label}: T7d expected 5 ruled answer lines, found {len(uniq)} at {uniq}")
                else:
                    ok(f"{label}: T7d has 5 ruled answer lines in test PDF")
    ok(f"{label}: geometry/box/keep-together checks done (content-based pages)")


def _mc_questions(mod):
    return {cflat(plain_html(it["question"])) for it in mod.TASKS[0]["items"]}


def _check_distinct_basic(m1, m2, n1, n2):
    q1, q2 = _mc_questions(m1), _mc_questions(m2)
    if q1 & q2:
        fail(f"MC question overlap between {n1} and {n2}: {q1 & q2}")
    else:
        ok(f"MC questions distinct between {n1} and {n2}")
    if m1.TASKS[2]["code"] == m2.TASKS[2]["code"]:
        fail(f"T3 code identical between {n1} and {n2}")
    if m1.TASKS[3]["sample_code"] == m2.TASKS[3]["sample_code"]:
        fail(f"T4 sample code identical between {n1} and {n2}")
    if m1.TASKS[4]["items"][0]["truth_values"] == m2.TASKS[4]["items"][0]["truth_values"]:
        fail(f"T5 truth table identical between {n1} and {n2}")
    if m1.TASKS[4]["items"][1]["insert_values"] == m2.TASKS[4]["items"][1]["insert_values"]:
        fail(f"T5 BST values identical between {n1} and {n2}")
    if sorted(m1.TASKS[5]["edges"]) == sorted(m2.TASKS[5]["edges"]):
        fail(f"T6 graph edges identical between {n1} and {n2}")
    if m1.TASKS[6]["frequencies"] == m2.TASKS[6]["frequencies"]:
        fail(f"T7 Huffman frequencies identical between {n1} and {n2}")
    ok(f"T3/T4/T5/T6/T7 builder data distinct between {n1} and {n2}")


def check_cross_tests():
    _check_distinct_basic(bft15, bft16a, "15", "16A")
    _check_distinct_basic(bft15, bft16b, "15", "16B")
    A, B = bft16a, bft16b
    # ---- detailed A vs B distinctness per plan
    qa = [cflat(plain_html(it["question"])) for it in A.TASKS[0]["items"]]
    qb = [cflat(plain_html(it["question"])) for it in B.TASKS[0]["items"]]
    if set(qa) & set(qb):
        fail(f"A/B MC questions overlap: {set(qa) & set(qb)}")
    for i, (ia, ib) in enumerate(zip(A.TASKS[0]["items"], B.TASKS[0]["items"])):
        oa = {cflat(plain_html(o)) for o in ia["options"]}
        ob = {cflat(plain_html(o)) for o in ib["options"]}
        if oa == ob:
            fail(f"A/B MC item {ia['label']} has identical option set")
    if [it["correct"] for it in A.TASKS[0]["items"]] == \
            [it["correct"] for it in B.TASKS[0]["items"]]:
        fail("A/B MC correct letter sequences identical")
    else:
        ok("A/B MC questions, options and letter sequences distinct")
    for i in range(4):
        if cflat(plain_html(A.TASKS[1]["items"][i]["question"])) == \
                cflat(plain_html(B.TASKS[1]["items"][i]["question"])):
            fail(f"A/B T2 item {i} question identical")
    if ("3B4" not in A.TASKS[1]["items"][0]["question"]
            or "2A7" in A.TASKS[1]["items"][0]["question"]
            or "2A7" not in B.TASKS[1]["items"][0]["question"]
            or "3B4" in B.TASKS[1]["items"][0]["question"]):
        fail("A/B T2a hex values not distinct as expected")
    else:
        ok("A/B T2 values/questions distinct")
    if A.TASKS[2]["code"] == B.TASKS[2]["code"] or \
            "def uprav" not in A.TASKS[2]["code"] or "def f(A, x):" not in B.TASKS[2]["code"]:
        fail("A/B T3 code/function not distinct")
    else:
        ok("A/B T3 code/functions distinct (uprav vs f)")
    if cflat(plain_html(A.TASKS[3]["items"][0]["question"])) == \
            cflat(plain_html(B.TASKS[3]["items"][0]["question"])):
        fail("A/B T4 problem question identical")
    if A.TASKS[3]["sample_code"] == B.TASKS[3]["sample_code"] or \
            "nejvetsi_rozdil" not in A.TASKS[3]["items"][0]["question"] or \
            "pocet_pari" not in B.TASKS[3]["items"][0]["question"]:
        fail("A/B T4 problem/function not distinct")
    else:
        ok("A/B T4 problems/functions distinct (nejvetsi_rozdil vs pocet_pari)")
    for idx, what in ((0, "formula"), (1, "BST"), (2, "perfect tree")):
        if cflat(plain_html(A.TASKS[4]["items"][idx]["question"])) == \
                cflat(plain_html(B.TASKS[4]["items"][idx]["question"])):
            fail(f"A/B T5 {what} question identical")
    if A.TASKS[4]["items"][0]["truth_values"] == B.TASKS[4]["items"][0]["truth_values"]:
        fail("A/B T5 formula/truth values identical")
    if A.TASKS[4]["items"][1]["insert_values"] == B.TASKS[4]["items"][1]["insert_values"]:
        fail("A/B T5 BST values identical")
    else:
        ok("A/B T5 formula/BST/perfect values distinct")
    if A.TASKS[5]["vertices"] == B.TASKS[5]["vertices"] or \
            A.TASKS[5]["edges"] == B.TASKS[5]["edges"] or \
            {w for _, _, w in A.TASKS[5]["edges"]} == \
            {w for _, _, w in B.TASKS[5]["edges"]}:
        fail("A/B T6 graph vertices/edges/weights not distinct")
    else:
        ok("A/B T6 graph vertices/edges/weights distinct")
    if A.TASKS[6]["frequencies"] == B.TASKS[6]["frequencies"]:
        fail("A/B T7 Huffman frequencies identical")
    ca = huffman_cost(A.TASKS[6]["frequencies"])
    cb = huffman_cost(B.TASKS[6]["frequencies"])
    if ca == cb:
        fail(f"A/B T7 Huffman costs identical ({ca})")
    else:
        ok(f"A/B T7 Huffman frequencies/trees/costs distinct ({ca} vs {cb})")
    if cflat(plain_html(A.TASKS[6]["items"][1]["question"])) == \
            cflat(plain_html(B.TASKS[6]["items"][1]["question"])):
        fail("A/B T7 grammar questions identical")
    if "A → A + b | b" not in A.TASKS[6]["items"][1]["question"] or \
            "S → S a | S b | c" not in B.TASKS[6]["items"][1]["question"]:
        fail("A/B T7 grammar rule structures not distinct as expected")
    else:
        ok("A/B T7 grammar structures distinct")
    if cflat(plain_html(A.TASKS[6]["items"][2]["question"])) == \
            cflat(plain_html(B.TASKS[6]["items"][2]["question"])):
        fail("A/B T7 RSA questions identical")
    if "p = 3" not in A.TASKS[6]["items"][2]["question"] or \
            "p = 7" not in B.TASKS[6]["items"][2]["question"]:
        fail("A/B T7 RSA input values not distinct as expected")
    else:
        ok("A/B T7 RSA values distinct")
    if cflat(plain_html(A.TASKS[6]["items"][3]["question"])) == \
            cflat(plain_html(B.TASKS[6]["items"][3]["question"])):
        fail("A/B T7d questions identical")
    if "append" not in A.TASKS[6]["items"][3]["question"] or \
            "řetězením" not in B.TASKS[6]["items"][3]["question"]:
        fail("A/B T7d topics not distinct as expected")
    else:
        ok("A/B T7d topics/answers distinct (dynamic array vs hashing)")


# ---------------------------------------------------------------- filled solutions
SOLUTION_RED_INT = 0x8B0000
INK_INT = 0x12314F


def _hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def _rel_luminance(rgb):
    def channel(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast_ratio(hex_a, hex_b):
    la = _rel_luminance(_hex_rgb(hex_a))
    lb = _rel_luminance(_hex_rgb(hex_b))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def check_filled_solutions(key, blank_doc, key_doc, filled_doc, cfg):
    module = cfg["module"]
    TASKS = module.TASKS
    label = f"filled-{key}"
    if filled_doc.page_count != 7:
        fail(f"{label}: expected 7 pages, got {filled_doc.page_count}")
    else:
        ok(f"{label}: 7 pages")
    for i, page in enumerate(filled_doc):
        r = page.rect
        if abs(r.width - PAGE_W) > 0.6 or abs(r.height - PAGE_H) > 0.6:
            fail(f"{label} p{i+1}: not A4 ({r.width:.2f}x{r.height:.2f})")
        txt = page.get_text()
        if "4EK153 – Teoretické základy informatiky" not in txt or \
                f"strana {i+1} / 7" not in txt:
            fail(f"{label} p{i+1}: footer missing")
        red_chars = sum(len(s["text"]) for s in pdf_spans(page)
                        if s["color"] == SOLUTION_RED_INT)
        if red_chars < 30:
            fail(f"{label} p{i+1}: too little dark-red solution text ({red_chars} chars)")
    title = (filled_doc.metadata or {}).get("title", "") or ""
    if "vyplněné řešení" not in title:
        fail(f"{label}: metadata title lacks 'vyplněné řešení': {title!r}")
    p1 = cflat(filled_doc[0].get_text())
    for req in ("– vyplněné řešení", "Pokyny:", "Maximum: 60 bodů", "7 úloh",
                "syntaktické chyby se nepenalizují", "slovní popis algoritmu",
                "částečný počet bodů", "Pomůcky: propiska, kalkulačka (ne mobil)",
                "Vzorové řešení je v tmavě červené", "barvy tokenů nejsou červené"):
        if cflat(req) not in p1:
            fail(f"{label} p1: missing required header/legend text {req!r}")
    # Identical bytes to blank/key would mean the variant was not filled.
    if sha256_of(OUT / FILLED_META[key]["output"]) == sha256_of(OUT / FILLED_META[key]["blank"]):
        fail(f"{label}: filled PDF identical to blank PDF")
    if sha256_of(OUT / FILLED_META[key]["output"]) == sha256_of(OUT / FILLED_META[key]["key"]):
        fail(f"{label}: filled PDF identical to answer key PDF")
    # Bounds: all non-footer text within printable content margins.
    outside = 0
    for i, page in enumerate(filled_doc):
        for s in pdf_spans(page):
            x0, y0, x1, y1 = s["bbox"]
            if "strana " in s["text"] or "4EK153 –" in s["text"]:
                continue
            if x0 < 44 or x1 > 551 or y0 < 30 or y1 > 796:
                outside += 1
                if outside <= 5:
                    fail(f"{label} p{i+1}: text outside content bounds "
                         f"({x0:.1f},{y0:.1f},{x1:.1f},{y1:.1f}) {s['text'][:40]!r}")
    if outside == 0:
        ok(f"{label}: text within content bounds")
    # MC parity: each item has solution line, correct option and reason.
    p1_text = filled_doc[0].get_text()
    p1_cf = cflat(p1_text)
    for it in TASKS[0]["items"]:
        idx = "ABCD".index(it["correct"])
        opt = plain_html(it["options"][idx])
        reason = plain_html(cfg["mc_reasons"][it["label"]])
        if cflat(f"Řešení {it['label']}: {it['correct']})") not in p1_cf:
            fail(f"{label} MC {it['label']}: solution answer line missing")
        if cflat(opt) not in p1_cf:
            fail(f"{label} MC {it['label']}: correct option text missing")
        if cflat(reason) not in p1_cf:
            fail(f"{label} MC {it['label']}: reasoning missing")
    ok(f"{label}: MC solution lines, correct options and reasons present")
    # Task 2/3 parity against key answers.
    for ti in (1, 2):
        page_cf = cflat(filled_doc[ti].get_text())
        for it in TASKS[ti]["items"]:
            if cflat(plain_html(it["answer"])) not in page_cf:
                fail(f"{label} task{ti+1} {it['label']}: key answer not shown")
    # Task 4: own code, walkthrough, complexity.
    p4_cf = cflat(filled_doc[3].get_text())
    for req in (cfg["own_walkthrough"], cfg["own_time"], cfg["own_memory"],
                cfg["own_approach"]):
        if cflat(req) not in p4_cf:
            fail(f"{label} task4: own solution text missing: {req[:50]!r}")
    fn = re.search(r"def\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(", TASKS[3]["sample_code"])
    if fn and cflat(f"def {fn.group(1)}(") not in p4_cf:
        fail(f"{label} task4: sample function code missing")
    # Code block on p4: syntax colours, none dark red, sufficient contrast.
    code_colors = {int(v.lstrip("#"), 16) for v in fsc._CODE_COLORS.values()}
    mono_colors = set()
    for s in pdf_spans(filled_doc[3]):
        if "Mono" in s["font"]:
            mono_colors.add(s["color"])
    if SOLUTION_RED_INT in mono_colors:
        fail(f"{label} task4: dark red found inside monospace code block")
    if len(mono_colors & code_colors) < 4:
        fail(f"{label} task4: code block has fewer than 4 syntax colours: "
             f"{sorted(hex(c) for c in mono_colors & code_colors)}")
    else:
        ok(f"{label} task4: syntax-coloured code block without dark red "
           f"({len(mono_colors & code_colors)} colours)")
    for name, hx in fsc._CODE_COLORS.items():
        cr = _contrast_ratio(hx, "#F8FAFC")
        if cr < 4.5:
            fail(f"{label}: code token colour {name} {hx} contrast {cr:.2f} < 4.5")
    red_cr = _contrast_ratio("#8B0000", "#FBF5F5")
    if red_cr < 7:
        fail(f"{label}: solution red contrast {red_cr:.2f} < 7")
    # Task 5 logic/trees: UDNF, BST inorder, ink tree, vector drawings.
    p5 = filled_doc[4]
    p5_flat = plain_html(TASKS[4]["items"][0]["answer"])
    rest5 = p5_flat[p5_flat.find("UDNF"):] if "UDNF" in p5_flat else p5_flat
    if "):" in rest5:
        rest5 = rest5.split("):", 1)[1]
    elif ":" in rest5:
        rest5 = rest5.split(":", 1)[1]
    tail = rest5.strip().rstrip(".")
    if cflat(tail) not in cflat(p5.get_text()):
        fail(f"{label} task5a: UDNF answer not shown")
    bst_ans = plain_html(TASKS[4]["items"][1]["answer"])
    m_in = re.search(r"Inorder:\s*([0-9,\s]+)", bst_ans)
    if m_in and cflat(m_in.group(1)) not in cflat(p5.get_text()):
        fail(f"{label} task5b: BST inorder not shown")
    if len(p5.get_drawings()) < 10:
        fail(f"{label} task5b: BST tree vector drawing missing")
    ink5 = sum(len(s["text"]) for s in pdf_spans(p5) if s["color"] == INK_INT)
    if ink5 < 5:
        fail(f"{label} task5b: tree labels not in dark ink ({ink5} chars)")
    # Task 6 graph: BFS/DFS sequences, working lines, MST working.
    p6 = filled_doc[5]
    p6_cf = cflat(p6.get_text())
    ans6 = plain_html(TASKS[5]["items"][0]["answer"])
    m_seq = re.search(r"BFS:\s*([A-Z,\s]+);\s*DFS:\s*([A-Z,\s]+)", ans6)
    if not m_seq:
        fail(f"{label} task6a: could not parse BFS/DFS answer for parity")
    else:
        if cflat(m_seq.group(1)) not in p6_cf:
            fail(f"{label} task6a: BFS sequence not shown")
        if cflat(m_seq.group(2)) not in p6_cf:
            fail(f"{label} task6a: DFS sequence not shown")
    for w in (cfg["graph_work"]["bfs"], cfg["graph_work"]["dfs"],
              cfg["graph_work"]["mst"]):
        if cflat(w) not in p6_cf:
            fail(f"{label} task6: graph working text missing: {w[:45]!r}")
    # Task 7: Huffman note/cost, grammar/RSA/append answers, ink tree.
    p7 = filled_doc[6]
    p7_cf = cflat(p7.get_text())
    q7 = plain_html(TASKS[6]["items"][0]["question"])
    freqs = {sym: int(n) for sym, n in re.findall(r"([A-Z]):\s*(\d+)", q7)}
    if freqs:
        total = sum(freq * len(cfg["codes"][sym]) for sym, freq in freqs.items())
        if cflat(f"{total} bitů") not in p7_cf:
            fail(f"{label} task7a: computed Huffman total {total} bitů missing")
        if cflat(cfg["huffman_note"]) not in p7_cf:
            fail(f"{label} task7a: Huffman note missing")
        if cflat("Výpočet ceny:") not in p7_cf:
            fail(f"{label} task7a: Huffman cost calculation line missing")
    for it in TASKS[6]["items"][1:]:
        if cflat(plain_html(it["answer"])) not in p7_cf:
            fail(f"{label} task7 {it['label']}: key answer not shown")
    if len(p7.get_drawings()) < 10:
        fail(f"{label} task7a: Huffman tree vector drawing missing")
    ink7 = sum(len(s["text"]) for s in pdf_spans(p7) if s["color"] == INK_INT)
    if ink7 < 5:
        fail(f"{label} task7a: tree labels not in dark ink ({ink7} chars)")
    ok(f"{label}: content parity, red/ink/contrast checks complete")


def render_pngs():
    temp = Path(os.environ.get("TEMP") or os.environ.get("TMP") or ".")
    out = temp / "opencode" / "final-tests-render"
    out.mkdir(parents=True, exist_ok=True)
    for stale in out.glob("*.png"):
        stale.unlink()
    paths = []
    fnames = ["15-finalni-test.pdf", "15-finalni-test-reseni.pdf",
              "16-finalni-test-dny1-5-A.pdf", "16-finalni-test-dny1-5-A-reseni.pdf",
              "16-finalni-test-dny1-5-B.pdf", "16-finalni-test-dny1-5-B-reseni.pdf"]
    fnames += [FILLED_META[key]["output"] for key in EXPECTED_FILLED]
    for fname in fnames:
        f = OUT / fname
        doc = fitz.open(f)
        stem = f.stem
        for i, page in enumerate(doc):
            png = out / f"{stem}-p{i+1}.png"
            page.get_pixmap(dpi=110).save(str(png))
            paths.append(png)
    info(f"rendered {len(paths)} page PNGs under {out}")
    for p in paths:
        print(f"  {p}")
    ok("page PNG renders created")


def main():
    print("== Final tests automated checks ==")
    if not check_baselines("start"):
        return 1
    check_stale_references()
    check_mock_untouched()
    run_builders()
    check_outputs()
    if not check_baselines("after builds"):
        return 1

    tests = [
        {
            "label": "test15",
            "variant": "15",
            "module": bft15,
            "title_expected": "Závěrečný test",
            "key_title_expected": "Závěrečný test – řešení a bodování",
            "test_pdf": OUT / "15-finalni-test.pdf",
            "key_pdf": OUT / "15-finalni-test-reseni.pdf",
        },
        {
            "label": "test16A",
            "variant": "16A",
            "module": bft16a,
            "title_expected": "Závěrečný test – dny 1–5 (varianta A)",
            "key_title_expected": "Závěrečný test – dny 1–5 (varianta A) – řešení a bodování",
            "test_pdf": OUT / "16-finalni-test-dny1-5-A.pdf",
            "key_pdf": OUT / "16-finalni-test-dny1-5-A-reseni.pdf",
        },
        {
            "label": "test16B",
            "variant": "16B",
            "module": bft16b,
            "title_expected": "Závěrečný test – dny 1–5 (varianta B)",
            "key_title_expected": "Závěrečný test – dny 1–5 (varianta B) – řešení a bodování",
            "test_pdf": OUT / "16-finalni-test-dny1-5-B.pdf",
            "key_pdf": OUT / "16-finalni-test-dny1-5-B-reseni.pdf",
        },
    ]
    for test in tests:
        label = test["label"]
        print(f"\n-- {label} --")
        doc = fitz.open(test["test_pdf"])
        key_doc = fitz.open(test["key_pdf"])
        test_text, key_text, flat, cf, key_flat = check_structure(test, doc, key_doc)
        check_mc(test, doc, key_doc, key_flat)
        check_content(test, doc, key_doc, flat, cf, key_flat, cflat(key_text))
        check_math(test, doc, key_doc)
        check_geometry(test, doc, key_doc)
        doc.close()
        key_doc.close()

    for key in EXPECTED_FILLED:
        print(f"\n-- filled-{key} --")
        meta = FILLED_META[key]
        blank_doc = fitz.open(OUT / meta["blank"])
        key_doc = fitz.open(OUT / meta["key"])
        filled_doc = fitz.open(OUT / meta["output"])
        check_filled_solutions(key, blank_doc, key_doc, filled_doc, bfsol.VARIANTS[key])
        blank_doc.close()
        key_doc.close()
        filled_doc.close()

    check_cross_tests()
    render_pngs()
    if not check_baselines("final"):
        return 1

    if NOTES:
        print("\nNotes:")
        for n in NOTES:
            print(f"  - {n}")
    if FAILURES:
        print(f"\nFAILED: {len(FAILURES)} problem(s)")
        for f in FAILURES:
            print(f"  - {f}")
        return 1
    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
