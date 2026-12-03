"""Exact, standard-library verifier for the V7-prime facet certificate."""

from collections import Counter, deque
import hashlib
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).parent


def mask(label):
    return sum(1 << (ord(c) - ord('A')) for c in label)


def coefficients():
    results = {}
    for line in (HERE / 'reference-inequalities.txt').read_text().splitlines():
        if ' (N = 7): ' not in line:
            continue
        name, equation = line.split(' (N = 7): ')
        if name not in {"F7", "V7", "V7'"}:
            continue
        lhs, rhs = equation.split(' >= ')
        terms = Counter()
        for sign, side in [(1, lhs), (-1, rhs)]:
            for term in side.split(' + '):
                label = term.lstrip('0123456789')
                multiplier = int(term[:-len(label)] or '1')
                terms[mask(label)] += sign * multiplier
        results[name] = {key: value for key, value in terms.items() if value}
    return results


def value(coeffs, vector):
    return sum(c * vector[x] for x, c in coeffs.items())


def read_graphs(name):
    return json.loads((HERE / "reference-graphs.json").read_text())["graphs"]


def small_cuts(n, edges):
    powers = [(1 << a, 1 << b, w) for a, b, w in edges]
    return [sum(w for a, b, w in powers if bool(k & a) != bool(k & b))
            for k in range(1 << n)]


def minflow(n, edges, subset, return_cut=False):
    source, sink = n, n + 1
    adj = [[] for _ in range(n + 2)]
    cap = []
    dst = []

    def add(a, b, ab, ba):
        adj[a].append(len(cap))
        adj[b].append(len(cap) + 1)
        cap.extend((ab, ba))
        dst.extend((b, a))

    limit = sum(w for a, b, w in edges) + 1
    for a, b, w in edges:
        add(a, b, w, w)
    for a in range(8):
        if subset & (1 << a):
            add(source, a, limit, 0)
        else:
            add(a, sink, limit, 0)

    result = 0
    while True:
        level = [-1] * (n + 2)
        level[source] = 0
        queue = deque([source])
        while queue and level[sink] < 0:
            a = queue.popleft()
            for i in adj[a]:
                b = dst[i]
                if cap[i] and level[b] < 0:
                    level[b] = level[a] + 1
                    queue.append(b)
        if level[sink] < 0:
            return (result, {i for i in range(n) if level[i] >= 0}) if return_cut else result

        ptr = [0] * (n + 2)

        def send(a, amount):
            if a == sink:
                return amount
            while ptr[a] < len(adj[a]):
                i = adj[a][ptr[a]]
                b = dst[i]
                if cap[i] and level[b] == level[a] + 1:
                    sent = send(b, min(amount, cap[i]))
                    if sent:
                        cap[i] -= sent
                        cap[i ^ 1] += sent
                        return sent
                ptr[a] += 1
            return 0

        while sent := send(source, limit):
            result += sent


def entropies(graph):
    n, edges = graph['vertices'], graph['edges']
    if n <= 15:
        cuts = small_cuts(n, edges)
        return [min(cuts[x::256]) for x in range(128)]
    return [minflow(n, edges, x) for x in range(128)]


def rank_mod(vectors, p=101):
    pivots = {}
    for row in vectors:
        row = [x % p for x in row]
        for col in range(len(row)):
            x = row[col]
            if not x:
                continue
            if col in pivots:
                row = [(a - x * b) % p for a, b in zip(row, pivots[col])]
            else:
                pivots[col] = [(v * pow(x, -1, p)) % p for v in row]
                break
    return len(pivots)

def domain(lhs):
    forbidden = []
    for (i, a), (j, b) in combinations(enumerate(lhs), 2):
        i, j = 1 << i, 1 << j
        both = i | j
        if not a & b:
            forbidden.append((both, both))
        if a & b == a:
            forbidden.append((both, i))
        if a & b == b:
            forbidden.append((both, j))
    return {x for x in range(1 << len(lhs))
            if all(x & bits != pattern for bits, pattern in forbidden)}


def read_map(name):
    lines = (HERE / 'reference-contraction.tsv').read_text().splitlines()
    cols = {line.split(': ', 1)[0][2:]: line.split(': ', 1)[1]
            for line in lines if line.startswith('# ') and ': ' in line}
    lhs = [mask(term) for term in cols['lhs'].split()]
    rhs = [mask(term) for term in cols['rhs'].split()]
    points = {}
    for line in lines:
        if line.startswith('#') or not line:
            continue
        word, *values = line.split('\t')
        if word == 'point':
            assert [mask(term) for term in values] == rhs
            continue
        assert len(word) == len(lhs) and set(word) <= {'0', '1'}
        index = sum((c == '1') << i for i, c in enumerate(word))
        assert index not in points
        points[index] = tuple(map(int, values))
    return lhs, rhs, points


def edges(lhs, points):
    for x in points:
        for i in range(len(lhs)):
            y = x ^ (1 << i)
            if x < y and y in points:
                yield x, y, i


def verify(name, coeffs):
    lhs, rhs, points = read_map(name)
    alpha = [coeffs[k] for k in lhs]
    beta = [-coeffs[k] for k in rhs]
    assert set(lhs) == {k for k, c in coeffs.items() if c > 0}
    assert set(rhs) == {k for k, c in coeffs.items() if c < 0}
    assert points.keys() == domain(lhs)
    assert all(len(row) == len(rhs) and all(0 <= w <= b for w, b in zip(row, beta))
               for row in points.values())
    for a in range(8):
        word = sum(1 << i for i, k in enumerate(lhs) if k & (1 << a))
        assert points[word] == tuple(b if k & (1 << a) else 0 for k, b in zip(rhs, beta))
    total = 0
    for x, y, i in edges(lhs, points):
        assert sum(abs(a - b) for a, b in zip(points[x], points[y])) <= alpha[i]
        total += 1
    print(name, len(points), 'words;', total, 'weighted edges verified', flush=True)

def checked_graph(graph):
    n, edges = graph["vertices"], graph["edges"]
    if type(n) is not int or n < 8:
        raise ValueError("invalid number of vertices")
    for a, b, w in edges:
        if (any(type(x) is not int for x in (a, b, w))
                or not (0 <= a < n and 0 <= b < n and a != b and w > 0)):
            raise ValueError("invalid graph edge")
    return entropies(graph)


def verified_file_hashes():
    for line in (HERE / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"incorrect SHA-256 for {name}")


def full_dimension():
    stars = []
    for mask in range(1, 256):
        k = bin(mask).count("1")
        if k % 2 == 0:
            sizes = [bin(mask & subset).count("1") for subset in range(128)]
            stars.append([min(a, k - a) for a in sizes])
    assert len(stars) == rank_mod(stars, 101) == 127


def relabel_BF_CG(terms):
    permutation = [0, 5, 6, 3, 4, 1, 2]
    return {
        sum(1 << permutation[i] for i in range(7) if k >> i & 1): x
        for k, x in terms.items()
    }


def main():
    if not __debug__:
        raise RuntimeError("Run without Python -O so all assertions are executed.")
    verified_file_hashes()
    name = "V7'"
    q = coefficients()[name]
    verify(name, q)
    full_dimension()
    print("Star rank: 127 modulo 101.", flush=True)
    relabeled = relabel_BF_CG(q)
    w = {i: relabeled.get(i, 0) - q.get(i, 0) for i in q.keys() | relabeled.keys()}
    published = [checked_graph(graph) for graph in read_graphs(name)]
    assert len(published) == 125
    assert all(value(q, row) == value(w, row) == 0 for row in published)
    witness = json.loads((HERE / "witness-graph.json").read_text())
    assert witness["vertices"] == 4743 and len(witness["edges"]) == 15270
    s = checked_graph(witness)
    assert s == json.loads((HERE / "witness-entropies.json").read_text())
    assert value(q, s) == 0 and value(w, s) == 2808750051872
    print("Witness: Q = 0; W = 2808750051872.", flush=True)
    for p in (101, 103, 107):
        assert rank_mod(published, p) == 125
        assert rank_mod(published + [s], p) == 126
        print(f"Rank 125 -> 126 modulo {p}.", flush=True)
    print("Verified: V7 prime defines a facet of HEC7.")


if __name__ == "__main__":
    main()
