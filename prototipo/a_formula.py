# A007835, formula. Uso: py a_formula.py 100
#
# Per n>=2: a(n) = numero di multinsiemi di n coppie (a,b) diverse da (0,0), interi >= 0,
#           con somma delle a = somma delle b = n-1.
#
# Due modi di calcolare lo STESSO numero. Non sono indipendenti dalla formula: controllano solo i conti.
#   lento(N): segue la definizione, coppia per coppia.
#   veloce(N): vedi il commento dentro.
import sys, time
from collections import Counter

PUBBLICATI = [1, 1, 3, 8, 21, 52, 124, 284, 629, 1352, 2829, 5777, 11544]   # DATA della voce, offset 1

def lento(N):
    """Le coppie (1,0) e (0,1) sono le foglie: il loro numero e' obbligato dalle altre coppie.
    Stato: (quante coppie non foglia, somma delle a, somma delle b)."""
    M = N - 1
    T = {(0, 0, 0): 1}
    tipi = [(a, b) for a in range(M + 1) for b in range(M + 1) if a + b >= 2 and a + b - 1 <= N - 2]
    for a, b in tipi:
        e = a + b - 1
        nuovo = dict(T)
        for (k, A, B), v in T.items():
            t = 1
            while (A + B - k) + t * e <= N - 2:
                c = (k + t, A + t * a, B + t * b)
                nuovo[c] = nuovo.get(c, 0) + v
                t += 1
        T = nuovo
    ris = Counter()
    for (k, A, B), v in T.items():
        n = A + B - k + 2
        if A <= n - 1 and B <= n - 1:       # servono n-1-A foglie (1,0) e n-1-B foglie (0,1)
            ris[n] += v
    return [1] + [ris[n] for n in range(2, N + 1)]

def veloce(N):
    """Ogni coppia non foglia ha eccesso a+b-1 >= 1 e gli eccessi sommano a n-2.
    Conto tutti i multinsiemi con quella somma, poi tolgo quelli con A >= n (cioe' somma dei b-1 <= -2)
    e quelli con B >= n. I due casi sono simmetrici e non capitano mai insieme: da qui il 2 *."""
    M = N - 2
    z = M                                   # posizione dello zero per la somma dei b-1
    T = [[0] * (2 * M + 1) for _ in range(M + 1)]
    T[0][z] = 1
    for m in range(1, M + 1):               # m = eccesso
        for b in range(m + 2):
            s = b - 1
            for E in range(m, M + 1):
                su, giu = T[E - m], T[E]
                for d in range(max(0, s), 2 * M + 1 + min(0, s)):
                    if su[d - s]:
                        giu[d] += su[d - s]
    return [1] + [sum(T[n - 2]) - 2 * sum(T[n - 2][:max(0, z - 1)]) for n in range(2, N + 1)]

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    t = time.time(); v = veloce(N); tv = time.time() - t
    k = min(N, 25); l = lento(k)
    p = min(N, len(PUBBLICATI))
    print(f"termini pubblicati riprodotti (n=1..{p}):", "OK" if v[:p] == PUBBLICATI[:p] and l[:p] == PUBBLICATI[:p] else "DIVERSO")
    print(f"veloce = lento per n=1..{k}:", "OK" if v[:k] == l else "DIVERSO")
    print(f"tempo di veloce({N}): {tv:.1f} s")
    for n, x in enumerate(v, 1):
        print(n, x)
