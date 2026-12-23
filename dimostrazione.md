# A007835: dimostrazione della formula

Un albero orientato è un albero senza radice in cui ogni arco ha un verso qualsiasi. Per ogni nodo si scrive la coppia (archi che entrano, archi che escono). a(n) è il numero di insiemi diversi di coppie che si ottengono dagli alberi orientati con n nodi. L'ordine delle coppie non conta, le ripetizioni sì.

La formula è questa: a(1) = 1 e, per ogni n ≥ 2, a(n) è il numero di insiemi di n coppie di interi ≥ 0, diverse da (0,0), in cui le entrate sommano a n-1 e le uscite sommano a n-1.

Si regge su questo teorema di V. V. Menon (1964):

> Per n ≥ 2, n coppie di interi ≥ 0 sono le coppie di un albero orientato se e solo se nessuna è (0,0), le entrate sommano a n-1 e le uscite sommano a n-1.

La dimostrazione qui sotto segue la stessa idea della sua, cioè induzione su n togliendo una foglia e abbassando di 1 un'altra coppia. Cambia la divisione in casi.

## Convenzioni

In una coppia (a,b) il primo numero sono le entrate, il secondo le uscite. La sua somma è a+b, cioè il numero di archi del nodo.

«Insieme» vuol dire sempre insieme con ripetizioni (multinsieme). Chiamo **buono** un insieme di n ≥ 2 coppie di interi ≥ 0 se nessuna è (0,0), le entrate sommano a n-1 e le uscite sommano a n-1.

Chiamo **foglia** una coppia di somma 1, cioè (0,1) oppure (1,0).

## 1. Le coppie di un albero formano un insieme buono

Un albero con n nodi ha n-1 archi. Ogni arco esce da un nodo ed entra in un altro, quindi conta una volta nelle uscite e una nelle entrate, e le due somme sono n-1. Con n ≥ 2 un nodo con la coppia (0,0) sarebbe staccato dagli altri, quindi non c'è.

## 2. Un insieme buono viene da un albero

Per induzione su n.

**n = 2.** C'è una sola entrata e una sola uscita, e nessuna delle due coppie è (0,0). Quindi le coppie sono (0,1) e (1,0), quelle dell'albero O→O.

**n ≥ 3.** Suppongo che ogni insieme buono di n-1 coppie venga da un albero, e prendo un insieme buono di n coppie.

*C'è almeno una foglia.* La somma di tutti i numeri è 2n-2. Se ogni coppia avesse somma almeno 2, sarebbe almeno 2n. Quindi una coppia ha somma minore di 2, e la somma è 1 perché (0,0) è esclusa.

*Caso 1: c'è una foglia (0,1).* Il suo arco deve arrivare a un nodo che abbia almeno un altro arco, altrimenti i due resterebbero staccati dal resto. Serve quindi una coppia (a,b) con a ≥ 1 e a+b ≥ 2, e c'è sempre. Se non ci fosse, ogni coppia con almeno un'entrata sarebbe (1,0). Le entrate sono n-1, quindi ci sarebbero n-1 coppie (1,0), che insieme alla foglia (0,1) sarebbero già tutte le n coppie. Ci sarebbe allora una sola uscita, mentre le uscite sono n-1, cioè almeno 2.

Tolgo la foglia (0,1) e abbasso (a,b) a (a-1,b). Le n-1 coppie che restano sono ancora un insieme buono:

- ho tolto un'entrata e un'uscita, quindi le due somme sono n-2;
- la coppia abbassata ha ancora numeri ≥ 0, perché a ≥ 1, e non è (0,0), perché la sua somma era almeno 2. Le altre non sono cambiate.

Quindi c'è un albero con n-1 nodi che ha queste coppie. Aggiungo un nodo nuovo con un arco verso un nodo che ha la coppia (a-1,b). Il nodo nuovo ha la coppia (0,1), l'altro torna ad avere (a,b) e i restanti non cambiano, quindi le coppie sono quelle di partenza. È ancora un albero, perché un nodo attaccato con un arco solo non crea cicli e non stacca niente.

*Caso 2: le foglie sono tutte (1,0).* Scambio i due numeri in tutte le n coppie. L'insieme resta buono, perché le due somme erano uguali e nessuna coppia diventa (0,0), e adesso ha una foglia (0,1). Per il caso 1 viene da un albero, e di quell'albero giro tutti gli archi. In ogni nodo entrate e uscite si scambiano di nuovo, quindi tornano le coppie di partenza. È ancora un albero, perché i nodi collegati tra loro sono gli stessi.

## 3. La formula

Per n ≥ 2 gli insiemi che si ottengono dagli alberi sono quindi tutti e soli quelli buoni, e a(n) li conta. Per n = 1 c'è solo il nodo isolato, con la coppia (0,0). Il valore a(1) = 1 va detto a parte, perché la formula esclude (0,0) e lì darebbe 0.

## Un esempio

Si legge scendendo con la terza colonna e risalendo con la quarta. Dove c'è più di una scelta ne va bene una qualsiasi: può uscire un altro albero, ma con le stesse coppie.

| n | Coppie | Scendendo | Risalendo |
|---|---|---|---|
| 5 | (0,1) (1,0) (1,1) (0,2) (2,0) | caso 1: tolgo (0,1), abbasso (2,0) a (1,0) | O→O←O←O→O |
| 4 | (1,0) (1,0) (1,1) (0,2) | caso 2: scambio i numeri in tutte le coppie | O←O←O→O |
| 4 | (0,1) (0,1) (1,1) (2,0) | caso 1: tolgo (0,1), abbasso (1,1) a (0,1) | O→O→O←O |
| 3 | (0,1) (0,1) (2,0) | caso 1: tolgo (0,1), abbasso (2,0) a (1,0) | O→O←O |
| 2 | (0,1) (1,0) | | O→O |

Lo scambio è stato fatto con n = 4, quindi gli archi si girano lì, prima di riattaccare la foglia tolta con n = 5.

## Controlli

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| a(n) | 1 | 1 | 3 | 8 | 21 | 52 | 124 | 284 |

Per n = 3 gli insiemi buoni sono tre: (0,1) (1,0) (1,1), poi (0,1) (0,1) (2,0) e (1,0) (1,0) (0,2).

Fino a n = 18 la formula dà gli stessi valori che si ottengono provando tutti gli alberi con tutti i versi degli archi. Fino a n = 26 coincide con un conteggio più veloce, sempre senza il teorema, che parte da O→O e attacca una foglia alla volta in tutti i modi possibili.

La costruzione della sezione 2 è stata eseguita alla lettera su tutti gli insiemi buoni fino a n = 17 e in 5.060 prove a caso con n = 20, 50, 100, 300 e 1000. Riesce sempre. I dettagli sono in `verifica\ESITO.md`.

## Riferimenti

- V. V. Menon, On the existence of trees with given degrees, Sankhyā Ser. A 26 (1964), 63-68, https://dspace.isical.ac.in/items/37ee7cf3-4950-4946-bebe-f8a3138df59a. È il Teorema 1, p. 64, con la dimostrazione alle pp. 64-66. Menon scrive le coppie al contrario, prima le uscite e poi le entrate.
- J. W. Moon, Counting Labelled Trees, Canadian Mathematical Monographs 1 (1970), p. 14, https://www.math.ucla.edu/~pak/hidden/papers/Moon-counting_labelled_trees.pdf. Riporta il teorema e lo attribuisce a Menon.
