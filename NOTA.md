# A007835: stato del lavoro

Scelta il 23/12/2026, aggiornata lo stesso giorno dopo la verifica, la letteratura e la dimostrazione. Voce: https://oeis.org/A007835

**Cosa conta.** Prendi un albero con n nodi e dai un verso a ogni arco. Per ogni nodo scrivi la coppia (archi che entrano, archi che escono). a(n) è il numero di insiemi diversi di coppie che si possono ottenere. L'ordine delle coppie non conta, le ripetizioni sì.

Nella voce ci sono 13 termini, nessuna formula e nessun programma. L'autore è P. Aubry (1994); a(12) e a(13) sono di Sean A. Irvine (2018).

## L'idea

Per n ≥ 2, n coppie di interi ≥ 0, tutte diverse da (0,0), vengono da un albero orientato **esattamente quando** le entrate sommano a n-1 e le uscite sommano a n-1.

**Questo fatto è già noto**: è un teorema di V. V. Menon (1964) e va citato come suo (vedi Letteratura).

Quindi a(n) è il numero di modi di scrivere (n-1, n-1) come somma di n coppie diverse da (0,0), senza badare all'ordine. Per n = 1 il valore è 1 a parte: un nodo solo, coppia (0,0).

La dimostrazione completa è in `dimostrazione.md`.

## Verificato

Tutto il dettaglio è in `verifica\ESITO.md`.

| Cosa | Come | Esito |
|---|---|---|
| I 13 termini pubblicati | formula | tutti uguali |
| a(1)-a(18) | conteggio diretto: tutti gli alberi, tutte le orientazioni, senza formula | tutti uguali alla formula |
| a(1)-a(26) | conteggio diretto attaccando una foglia alla volta, senza formula | tutti uguali alla formula |
| a(1)-a(100) | formula, secondo metodo e programma PARI | uguali tra loro, a(100) = 79030184760319694564 |
| La costruzione della dimostrazione | eseguita su tutti gli insiemi fino a n = 17 e in 5.060 prove a caso con n da 20 a 1000 | riesce sempre |
| Commento della voce «a(5)=23» | conteggio diretto e test di isomorfismo | sbagliato: gli alberi orientati sono 27, gli insiemi 21, come in DATA |

I termini nuovi cominciano da a(14): 22620, 43529, 82409, 153677, 282634, 513146, 920628.

Anche i gruppi elencati in quel commento danno 21: tolgono 1+1+2+1+1 = 6 da 27.

**Cosa non dicono i controlli.** Da a(27) in poi la garanzia è la dimostrazione: tutti i calcoli che arrivano a 100 partono dallo stesso fatto, e se fosse sbagliato sbaglierebbero insieme.

## Il programma PARI, riga per riga

`seq(n)` dà a(1), ..., a(n). Non costruisce alberi. Sceglie solo i nodi che non sono foglie, perché a quel punto le foglie sono obbligate. Si parte da 2 foglie, e ogni nodo di somma s aggiunge s-1 nodi, cioè sé stesso e altre s-2 foglie.

T[k] raccoglie le scelte che danno k nodi in tutto. È un polinomio, e il numero davanti a y^i dice quante scelte hanno in tutto i entrate. Per esempio T[4] = 2 + 2y + 3y² + 2y³ + y⁴.

- **Riga 1.** `vector(n+1)` crea le caselle, tutte a 0. Ce n'è una in più di n perché T[2] deve esistere anche con n = 1. `T[2]=1` perché con 2 nodi c'è una scelta sola, le due foglie e nient'altro.
- **Riga 2.** Passa in rassegna i tipi di nodo (a,b) con almeno 2 archi e aggiunge un nodo di quel tipo alle scelte già trovate. Il nodo porta a+b-1 nodi in più, quindi si prende da T[k-a-b+1], e a entrate in più, quindi si moltiplica per y^a. k va in avanti, così lo stesso tipo si può usare più volte, come in (2,0) (2,0).
- **Riga 3.** Le foglie (1,0) sono k-1 meno le entrate dei nodi scelti, le foglie (0,1) sono k-1 meno le loro uscite. Se uno dei due numeri è negativo la scelta non vale. `if(i<k, 1, -1)` somma le scelte con meno di k entrate e toglie quelle con almeno k. Le toglie perché tra quelle sommate ce ne sono alcune con troppe uscite, che il programma non vede dato che segue solo le entrate. Sono tante quante quelle con troppe entrate, perché basta scambiare i due numeri in tutte le coppie. Nessuna scelta ha troppe entrate e anche troppe uscite, perché le foglie sono sempre almeno 2. Quindi a(4) = (2+2+3+2) - 1 = 8. `k==1` è a parte, perché a(1) = 1 è il nodo isolato.

## Letteratura

- **Il fatto è di Menon.** V. V. Menon, *On the existence of trees with given degrees*, Sankhyā Ser. A 26 (1964), 63-68, Teorema 1, p. 64: stesse ipotesi, stessa idea di dimostrazione (pp. 64-66). Le coppie lì sono scritte al contrario, prima le uscite. Letto sulla scansione dell'Indian Statistical Institute, https://dspace.isical.ac.in/items/37ee7cf3-4950-4946-bebe-f8a3138df59a (indirizzo permanente http://hdl.handle.net/10263/675). In Chrome la pagina può restare vuota, nel browser dell'app Claude si apre.
- Lo riporta anche J. W. Moon, *Counting Labelled Trees* (Canadian Mathematical Monographs 1, 1970), p. 14, che lo attribuisce a Menon: https://www.math.ucla.edu/~pak/hidden/papers/Moon-counting_labelled_trees.pdf
- **Da non citare la formula stampata subito sotto in Moon**, che dice quanti alberi hanno coppie assegnate: è sbagliata da n = 4 in poi. Con le coppie (1,0), (2,0), (0,1), (0,2) dà 2, ma l'albero è uno solo.
- **Berger e Müller-Hannemann**, *How to Attack the NP-complete Dag Realization Problem in Practice*, https://arxiv.org/abs/1203.3636, letto per intero: il fatto lì non c'è. Studiano le stesse sequenze con al più n-1 archi («forest sequences», p. 2). Il Teorema 2 (p. 8) e l'appendice (pp. 14-15) partono sempre da una sequenza che si sa già realizzare, e che si possa fare sempre non lo dicono.
- Beineke e Harary (1965), https://doi.org/10.1112/jlms/s1-40.1.87, danno un criterio vicino per i grafi orientati connessi. Letto solo come lo riporta la tesi di Nichterlein (2014), Teorema 3.6, p. 39. Per arrivare al fatto serve un passo in più.
- La formula per a(n) e il conteggio non sono stati trovati (web, alphaXiv, OpenAlex, archivio OEIS del 23/12). Non vuol dire che non esistano.
- A000041 ha già in un commento l'analogo per gli alberi non orientati: le sequenze di gradi sono le partizioni di n-2.
- La lettera di Aubry del 1994 non contiene formule. La sua tabella è diversa dalla voce da n = 7 in poi (122 invece di 124).

## Voci vicine

- **A176479**, commento di N. Apostolakis (2016): «counts the bi-degree sequences of directed trees with n edges». **Così com'è scritto è sbagliato.** I suoi valori sono 2, 9, 44, 225.
  - Con 2 archi gli insiemi di coppie sono 3, e messi in fila in tutti i modi fanno 6 + 3 + 3 = 12 sequenze. Il 9 non esce in nessuno dei due casi.
  - Le sequenze ordinate sono sempre in numero pari, perché girando tutti gli archi si accoppiano a due a due. 9 e 225 sono dispari.
  - Sulla definizione che aveva in mente c'è solo un'ipotesi. Nella sua formula sembra mancare la scelta di quali nodi hanno archi in entrata, con uno scarto di 1 nelle uscite. Nei suoi due articoli su questi temi (arXiv:1804.01214 e 1807.11602, consultati in parte) non c'è una definizione diversa.
- **A103882** è la versione ordinata: conta le sequenze di coppie degli alberi orientati con n archi e i nodi in fila. La formula nel titolo della voce conta proprio questo, con i = numero di nodi senza archi in entrata. Il teorema di Menon vale già in questa forma. Controllato sugli alberi fino a 5 archi. La voce non parla di alberi. È un possibile secondo contributo, da tenere separato.

## Manca

**Inviata il 23/12/2026** alle 22:53 ora italiana (16:53 EST), revisione #25, stato «proposed». La bozza è su https://oeis.org/draft/A007835. Prima dell'invio i 7 campi coincidevano con `scheda_invio.md` e il b-file sul sito con `b007835.txt`. Nessuna nota per gli editor.

1. L'approvazione degli editor. Se scrivono in «Discussion of this draft» arriva una mail, e Mauri risponde in quel riquadro. I fatti per rispondere sono in fondo a `scheda_invio.md`.
2. Dopo l'approvazione, controllare che il link del b-file sia diventato `b007835.txt`. Nella bozza è `b007835_1.txt`, un nome provvisorio: secondo la [guida di OEIS](https://oeis.org/wiki/How_to_add_a_comment,_more_terms,_or_a_b-file_(short_version)) cambia da solo con l'approvazione.

Il programma è stato provato il 23/12/2026 anche su https://sagecell.sagemath.org (PARI 2.17.3), perché il sito di PARI non rispondeva: `seq(13)` dà i 13 termini di OEIS e `seq(100)[100]` dà 79030184760319694564. Lì la funzione va messa su una riga sola, perché su tre righe la pagina restava appesa.

I testi per OEIS (commenti, note, risposte agli editor) li scrive Mauri: https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions

## File

- `dimostrazione.md`: la dimostrazione della formula. È di Mauri; il testo l'ha steso Claude dopo la sua spiegazione in chat del 23/12/2026
- `a007835.gp`: il programma PARI
- `b007835.txt`: il b-file, 100 termini
- `scheda_invio.md`: i campi da incollare su OEIS, i passi sul sito e i fatti per rispondere agli editor
- `verifica\ESITO.md`: cosa dicono e cosa non dicono i controlli, e come rifarli. Gli script sono nella stessa cartella, le uscite in `verifica\esiti\`
- `prototipo\a_formula.py`: la formula, calcolata in due modi. `py a_formula.py 100`
- `prototipo\b_conteggio_diretto.py` e `ContaOrientazioni.java`: il conteggio diretto. `py b_conteggio_diretto.py 18` (circa 2 minuti; servono networkx e Java)
- `prototipo\esiti\`: le uscite dei due programmi, del 23/12/2026
