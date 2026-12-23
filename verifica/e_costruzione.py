"""Controllo (e): la costruzione della dimostrazione, eseguita davvero.

La dimostrazione dice che n coppie diverse da (0,0), con entrate e uscite che sommano a n-1, vengono sempre da un
albero, e dice come costruirlo: togli una foglia, abbassa di 1 la coppia a cui era attaccata, ripeti. Qui si prova:

  1) su TUTTI gli insiemi di coppie possibili per n = 2..N, elencati uno per uno (il loro numero deve dare a(n):
     e' un altro conteggio, fatto senza la formula);
  2) su insiemi presi a caso con n = 20, 50, 100, 300 e 1000.

Per ogni insieme si costruiscono gli archi e poi si controlla, senza fidarsi della costruzione, che siano n-1, che
uniscano tutti i nodi (quindi e' un albero) e che ogni nodo abbia proprio la coppia chiesta.

Uso: python e_costruzione.py [N]     (17 se manca: meno di un minuto, su 6 processi)
"""
import random
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor


def costruisci(coppie):
    """Archi (da, a) di un albero in cui il nodo i ha la coppia coppie[i]. E' dimostrazione.md, sezione 2, alla lettera."""
    a, b = [p[0] for p in coppie], [p[1] for p in coppie]           # le entrate e le uscite di ogni nodo
    vivi, passi = list(range(len(coppie))), []
    while len(vivi) > 2:                                            # si scende
        foglia = next((i for i in vivi if (a[i], b[i]) == (0, 1)), None)
        if foglia is None:                                          # caso 2: scambio i due numeri in tutte le coppie
            assert any((a[i], b[i]) == (1, 0) for i in vivi), "non c'e' nessuna foglia: la dimostrazione e' falsa"
            a, b = b, a
            passi.append("gira")
        else:                                                       # caso 1: tolgo la foglia (0,1) e abbasso una coppia
            nodo = next((i for i in vivi if a[i] >= 1 and a[i] + b[i] >= 2), None)
            assert nodo is not None, "nessuna coppia riceve la foglia: la dimostrazione e' falsa"
            vivi.remove(foglia)
            a[nodo] -= 1
            passi.append((foglia, nodo))
    i, j = vivi                                                     # n = 2
    assert sorted([(a[i], b[i]), (a[j], b[j])]) == [(0, 1), (1, 0)], "alla fine non restano (0,1) e (1,0)"
    archi = [(i, j) if b[i] else (j, i)]
    for passo in reversed(passi):                                   # si risale
        if passo == "gira":
            archi = [(y, x) for x, y in archi]                      # giro gli archi che ci sono fin qui
        else:
            archi.append(passo)                                     # riattacco la foglia
    return archi


def controlla(coppie, archi):
    """Vero se gli archi formano un albero e ogni nodo ha la sua coppia. Non usa niente della costruzione."""
    n = len(coppie)
    entra, esce, capo = [0] * n, [0] * n, list(range(n))
    for da, verso in archi:
        esce[da] += 1
        entra[verso] += 1
        x, y = da, verso
        while capo[x] != x:
            x = capo[x] = capo[capo[x]]
        while capo[y] != y:
            y = capo[y] = capo[capo[y]]
        if x == y:
            return False                                            # un ciclo
        capo[x] = y
    return len(archi) == n - 1 and list(zip(entra, esce)) == list(coppie)


def tutti(n, prima):
    """Tutti gli insiemi (con ripetizioni) di n coppie diverse da (0,0) con entrate e uscite che sommano a n-1,
    in cui la coppia piu' grande e' 'prima'."""
    def scegli(k, A, B, massima, scelte):                           # coppie in ordine decrescente
        if k == 0:
            if A == B == 0:
                yield tuple(scelte)
            return
        if A + B < k:                                               # ogni coppia ha somma almeno 1
            return
        for x in range(min(A, massima[0]), -1, -1):
            for y in range(min(B, massima[1] if x == massima[0] else B), -1, -1):
                if x or y:
                    yield from scegli(k - 1, A - x, B - y, (x, y), scelte + [(x, y)])
    yield from scegli(n - 1, n - 1 - prima[0], n - 1 - prima[1], prima, [prima])


def prova(lavoro):
    """Per una coppia piu' grande fissata: (n, insiemi elencati, alberi giusti)."""
    n, prima = lavoro
    esiti = [controlla(coppie, costruisci(coppie)) for coppie in tutti(n, prima)]
    return n, len(esiti), sum(esiti)


def a_caso(n, rng):
    """n coppie a caso: k nodi con entrata >= 1, gli altri con uscita >= 1, il resto delle uscite distribuito a caso."""
    k = rng.randint(1, n - 1)
    a, b = [1] * k + [0] * (n - k), [0] * k + [1] * (n - k)
    peso = [rng.random() ** rng.choice((1, 3, 10)) for _ in range(n)]
    for i in rng.choices(range(k), weights=peso[:k], k=n - 1 - k):
        a[i] += 1
    for i in rng.choices(range(n), weights=peso[::-1], k=k - 1):
        b[i] += 1
    coppie = list(zip(a, b))
    rng.shuffle(coppie)
    return coppie


if __name__ == "__main__":
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "prototipo"))
    from a_formula import veloce                                    # solo per confrontare quanti sono
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    f, errori, quanti, buoni = veloce(N), 0, Counter(), Counter()
    lavori = [(n, (x, y)) for n in range(N, 1, -1) for x in range(n) for y in range(n) if x or y]
    with ProcessPoolExecutor(6) as gruppo:
        for n, q, b in gruppo.map(prova, lavori, chunksize=4):
            quanti[n] += q
            buoni[n] += b
    print(" n  insiemi  alberi costruiti e controllati")
    for n in range(2, N + 1):
        ok = quanti[n] == buoni[n] == f[n - 1]
        errori += not ok
        print(f"{n:>2} {quanti[n]:>8} {buoni[n]:>8}  {'ok' if ok else 'NON TORNA'}")
    rng, prove = random.Random(7835), 0
    for n in [20, 50, 100, 300, 1000]:
        for _ in range(60000 // n):
            coppie = a_caso(n, rng)
            assert sum(p[0] for p in coppie) == sum(p[1] for p in coppie) == n - 1 and (0, 0) not in coppie
            prove += 1
            errori += not controlla(coppie, costruisci(coppie))
    print(f"insiemi a caso con n = 20, 50, 100, 300 e 1000: {prove} prove")
    print("ESITO:", "la costruzione riesce sempre" if not errori else f"NON TORNA ({errori} errori)")
    sys.exit(bool(errori))
