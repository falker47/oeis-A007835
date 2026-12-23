"""Controllo (d): conta a(n) senza formula, attaccando una foglia alla volta. Il conteggio lo fa Foglie.java.

A differenza di (c) non usa il fatto da dimostrare: parte da n = 2 e costruisce gli insiemi di coppie di tutti gli
alberi, uno strato dopo l'altro. Perche' cosi' non se ne perde nessuno e' scritto in testa a Foglie.java.
La formula serve solo per il confronto finale.

Uso: python d_foglie.py [N]     (26 se manca: circa 10 secondi; ogni nodo in piu' quasi raddoppia tempo e memoria)
"""
import subprocess
import sys
from pathlib import Path

qui = Path(__file__).resolve().parent
sys.path.insert(0, str(qui.parent / "prototipo"))
from a_formula import veloce

N = int(sys.argv[1]) if len(sys.argv) > 1 else 26
r = subprocess.run(["java", "-Xmx1800m", "-Djava.util.concurrent.ForkJoinPool.common.parallelism=8",
                    str(qui / "Foglie.java"), str(N)], capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr)
f, sbagliati = veloce(N), []
print(" n    diretto    formula")
for riga in r.stdout.splitlines():
    n, c, ms = map(int, riga.split())
    ok = c == f[n - 1]
    print(f"{n:>2} {c:>10} {f[n-1]:>10}  {'ok' if ok else 'DIVERSO'}  {ms / 1000:.1f} s")
    if not ok:
        sbagliati.append(n)
print("ESITO:", f"uguali per n = 1..{N}" if not sbagliati and n == N else f"NON TORNA per n = {sbagliati}")
sys.exit(bool(sbagliati) or n != N)
