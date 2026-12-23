# A007835, conteggio diretto: tutti gli alberi, tutte le orientazioni. Uso: py b_conteggio_diretto.py 17
# Serve networkx (genera gli alberi) e Java (prova le orientazioni). La formula serve solo per il confronto finale.
import sys, os, subprocess, itertools
import networkx as nx
qui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, qui)
from a_formula import veloce, PUBBLICATI

N = int(sys.argv[1]) if len(sys.argv) > 1 else 15
A000055 = [1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159, 7741, 19320, 48629, 123867]   # n=1..18

def padri(T):
    p = {0: -1}; ordine = [0]
    for v in ordine:
        for w in T[v]:
            if w not in p:
                p[w] = v; ordine.append(w)
    pos = {v: i for i, v in enumerate(ordine)}
    return [pos[p[v]] if p[v] >= 0 else -1 for v in ordine]

alberi = {1: [[-1]]}
for n in range(2, N + 1):
    alberi[n] = [padri(T) for T in nx.nonisomorphic_trees(n)]
k = min(N, len(A000055))
print(f"numero di alberi = A000055 per n=1..{k}:", "OK" if [len(alberi[n]) for n in range(1, k + 1)] == A000055[:k] else "DIVERSO")

# n=5 a parte, con un secondo metodo (isomorfismo vero, nessun hash): serve per il commento sbagliato della voce
if N >= 5:
    visti = {}
    for p in alberi[5]:
        for bit in itertools.product((0, 1), repeat=4):
            D = nx.DiGraph(); D.add_nodes_from(range(5))
            for i, b in enumerate(bit, 1):
                D.add_edge(*((i, p[i]) if b else (p[i], i)))
            chiave = tuple(sorted((D.in_degree(v), D.out_degree(v)) for v in D))
            L = visti.setdefault(chiave, [])
            if not any(nx.is_isomorphic(D, E) for E in L):
                L.append(D)
    print("n=5: alberi orientati", sum(map(len, visti.values())), "- insiemi distinti", len(visti),
          "- gruppi con lo stesso insieme", sorted(len(L) for L in visti.values() if len(L) > 1))

f = veloce(N)
testo = "\n".join(" ".join(map(str, p)) for n in range(1, N + 1) for p in alberi[n])
r = subprocess.run(["java", "-Xmx6g", os.path.join(qui, "ContaOrientazioni.java")], input=testo, capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr)
print(" n   alberi    diretto    formula")
for riga in r.stdout.splitlines():
    n, t, c, ms = map(int, riga.split())
    print(f"{n:>2} {t:>8} {c:>10} {f[n-1]:>10}  {'OK' if c == f[n-1] else 'DIVERSO'}  {ms/1000:.1f} s{'' if n <= len(PUBBLICATI) else '  <- termine nuovo'}")
