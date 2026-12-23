"""Controllo (f): crea ../b007835.txt e lo ricontrolla rileggendolo dal disco, riga per riga.

Formato chiesto da OEIS (https://oeis.org/SubmitB.html): righe "n a(n)" con uno spazio in mezzo, solo ASCII,
una riga vuota in fondo.

I numeri scritti vengono dalla formula (prototipo/a_formula.py). Quelli riletti si confrontano uno per uno con il
secondo metodo (c_secondo_metodo.py) e con i 13 termini pubblicati. Alla fine stampa un'impronta, cioe' un numero solo
che dipende da tutti i termini: il programma PARI deve dare la stessa (vedi esiti/g_pari.txt).

Uso: python f_bfile.py scrivi     crea il file e lo controlla
     python f_bfile.py            controlla il file che c'e'
"""
import re
import sys
from pathlib import Path

qui = Path(__file__).resolve().parent
sys.path.insert(0, str(qui.parent / "prototipo"))
from a_formula import PUBBLICATI, veloce
from c_secondo_metodo import serie_a

FILE = qui.parent / "b007835.txt"
N = 100


def scrivi():
    FILE.write_bytes("".join(f"{n} {a}\n" for n, a in enumerate(veloce(N), 1)).encode("ascii") + b"\n")


def impronta(valori):
    h = 0
    for v in valori:
        h = (h * 1000003 + v) % (2**127 - 1)
    return h


def controlla():
    """Rilegge il file e restituisce (termini, elenco dei problemi)."""
    grezzo, problemi = FILE.read_bytes(), []
    if set(grezzo) - set(b"0123456789 \n"):
        problemi.append("ci sono caratteri diversi da cifre, spazi e a capo")
    if not grezzo.endswith(b"\n\n") or grezzo.endswith(b"\n\n\n"):
        problemi.append("in fondo non c'e' una riga vuota sola")
    righe = grezzo.decode("ascii", "backslashreplace").rstrip("\n").split("\n")
    storte = [r for r in righe if not re.fullmatch(r"[1-9]\d* [1-9]\d*", r)]
    if storte:
        return [], problemi + [f"righe scritte male: {storte[:3]}"]
    coppie = [tuple(map(int, r.split(" "))) for r in righe]
    if [n for n, _ in coppie] != list(range(1, N + 1)):
        problemi.append(f"gli n non sono 1..{N} in ordine")
    for nome, attesi in (("secondo metodo", serie_a(N)), ("pubblicati", PUBBLICATI)):
        diversi = [n for (n, v), w in zip(coppie, attesi) if v != w]
        print(f"{nome:14}: {len(attesi)} righe confrontate,", f"DIVERSE per n = {diversi}" if diversi else "tutte uguali")
        if diversi:
            problemi.append(f"non torna: {nome}")
    return [v for _, v in coppie], problemi


if __name__ == "__main__":
    if sys.argv[1:] == ["scrivi"]:
        scrivi()
    termini, problemi = controlla()
    if not problemi:
        print(f"{FILE.name}: {len(termini)} righe, {FILE.stat().st_size} byte, a({N}) = {termini[-1]}")
        print("impronta dei primi 31 termini:", impronta(termini[:31]))
        print("impronta di tutti i termini:  ", impronta(termini))
    print("ESITO:", "il file va bene" if not problemi else f"NON VA BENE: {problemi}")
    sys.exit(bool(problemi))
