"""Controllo (c): a(1..100) con un secondo metodo. Non usa il codice di a_formula.py, se non per il confronto finale.

Parte dallo stesso fatto della formula: per n >= 2, a(n) e' il numero di insiemi (con ripetizioni) di n coppie
diverse da (0,0) con somma delle entrate n-1 e somma delle uscite n-1. Se il fatto fosse sbagliato, sbaglierebbe anche
questo programma: controlla i conti, non la dimostrazione.

a_formula.py aggiunge un tipo di coppia alla volta e tratta a parte le foglie. Qui non si fa ne' una cosa ne' l'altra:
si contano gli insiemi in base a quante coppie hanno.

    H(n; A, B) = insiemi di n coppie con somma delle entrate A e somma delle uscite B

Conto ogni insieme n volte: una per ogni coppia v che contiene e per ogni k da 1 a quante volte v compare
(le volte sommate su tutte le v fanno n). Tolte k copie di v resta un insieme qualunque di n-k coppie. Quindi

    n * H(n; A, B) = somma su k = 1..n e su ogni coppia v = (i,j) diversa da (0,0) di H(n-k; A - k*i, B - k*j)

La divisione per n deve venire sempre esatta: e' un controllo in piu'.

Uso: python c_secondo_metodo.py [N]     (100 se manca; circa 20 secondi)
"""
import sys
import numpy as np


def serie_a(N):
    """La lista a(1), ..., a(N), come veloce(N) di a_formula.py."""
    vuoto = np.zeros((N, N), dtype=object)                  # riga = somma delle entrate, colonna = somma delle uscite
    H = [vuoto.copy()]
    H[0][0, 0] = 1                                          # nessuna coppia: somme zero
    a = [1]                                                 # n = 1 a parte: un nodo solo, coppia (0,0)
    for n in range(1, N + 1):
        totale = vuoto.copy()
        for k in range(1, n + 1):
            S = H[n - k].copy()                             # S[A,B] = somma di H(n-k; A-k*i, B-k*j) su tutte le (i,j)
            for r in range(k, N):
                S[r] += S[r - k]
            for c in range(k, N):
                S[:, c] += S[:, c - k]
            totale += S - H[n - k]                          # tolgo il caso (i,j) = (0,0)
        assert not (totale % n).any(), "divisione non esatta"
        H.append(totale // n)
        if n >= 2:
            a.append(H[n][n - 1, n - 1])
    return a


if __name__ == "__main__":
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "prototipo"))
    from a_formula import PUBBLICATI, veloce                # solo adesso, per il confronto
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    a, f = serie_a(N), veloce(N)
    diversi = [n for n, (x, y) in enumerate(zip(a, f), 1) if x != y]
    pubblicati = a[:len(PUBBLICATI)] == PUBBLICATI[:N]
    for n in [k for k in (13, 14, 18, 19, 25, 50, 75, 100) if k <= N]:
        print(f"a({n}) = {a[n - 1]}")
    print("termini pubblicati:", "tutti uguali" if pubblicati else "DIVERSI")
    print(f"ESITO: a(1..{N}) con il secondo metodo e con la formula:",
          "tutti uguali" if not diversi else f"DIVERSI per n = {diversi}")
    sys.exit(bool(diversi) or not pubblicati)
