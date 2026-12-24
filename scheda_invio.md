# Scheda di invio per A007835

Preparata il 23/12/2026. La voce è ferma alla revisione 22 del 05/02/2018, finisce ancora con 11544 e non ha modifiche in corso.
Cambiano solo i 7 campi qui sotto.

## Prima: nessuna frase da scrivere

Il teorema va in FORMULA, in simboli, come per A290667. In COMMENTS servirebbe una frase scritta da te, perché OEIS [vieta](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions) di far scrivere i commenti a un'AI.

Resta da provare il programma, se non l'hai ancora fatto: OEIS vieta di inviarne uno scritto da un'AI senza sapere come funziona e che limiti ha. Incolla `a007835.gp` su https://pari.math.u-bordeaux.fr/gpwasm.html: `seq(13)` deve dare i 13 termini di oggi e `seq(100)[100]` deve dare 79030184760319694564.

## I campi

### DATA

Sostituisci tutto. I primi 13 termini restano quelli di oggi. Sono 254 caratteri, OEIS ne vuole circa 260.

```
1, 1, 3, 8, 21, 52, 124, 284, 629, 1352, 2829, 5777, 11544, 22620, 43529, 82409, 153677, 282634, 513146, 920628, 1633362, 2867957, 4986805, 8592084, 14676528, 24866454, 41807554, 69779111, 115659650, 190446864, 311626381, 506862118, 819699649, 1318370419
```

### COMMENTS

Non sostituire tutto: nel campo ci sono i disegni degli alberi. Cambia solo l'ultima riga, quella che oggi finisce con `so a(5)=23, as claimed.` Deve diventare:

```
There are no other duplications, so a(5)=21, as claimed. [Corrected by ~~~~]
```

È la [regola OEIS](https://oeis.org/wiki/Style_Sheet#Comments) per gli errori nei commenti di altri: si correggono sul posto e chi corregge firma tra parentesi quadre.

### LINKS

Aggiungi Menon sotto Aubry e sopra «Index entries»: l'ordine è alfabetico per autore, con gli indici alla fine.

```
V. V. Menon, <a href="https://dspace.isical.ac.in/items/37ee7cf3-4950-4946-bebe-f8a3138df59a">On the existence of trees with given degrees</a>, Sankhyā Ser. A 26 (1964), 63-68.
```

Il link del b-file non incollarlo: lo propone il sito quando carichi `b007835.txt` (passo 5). Deve stare in cima, sopra Aubry, ed essere come questo. Se al posto di `1..100` c'è `MIN..MAX`, lascialo: lo riempie il sito.

```
Maurizio Falconi, <a href="/A007835/b007835.txt">Table of n, a(n) for n = 1..100</a>
```

### FORMULA

Il campo oggi è vuoto. È il conteggio che hai spiegato tu, scritto in simboli. Di inglese c'è solo il rimando a Menon.

```
a(n) = [x^(n-1) y^(n-1) z^n] Product_{i>=0, j>=0, i+j>0} 1/(1 - z*x^i*y^j) for n >= 2, by Theorem 1 of Menon (see Links). - ~~~~
```

Come si legge (OEIS chiede di inviare solo quello che si capisce): ogni coppia (i,j) diversa da (0,0) si può prendere quante volte si vuole, e ogni volta porta un fattore z*x^i*y^j. Quindi z conta le coppie, x le entrate e y le uscite. Il coefficiente di x^(n-1) y^(n-1) z^n conta gli insiemi di n coppie in cui le entrate sommano a n-1 e le uscite anche, e per il teorema di Menon sono proprio quelli degli alberi. Dà tutti i termini di DATA da a(2) ad a(34), controllati uno per uno.

### PROG

Il campo oggi è vuoto. È `a007835.gp` con la tua firma in fondo. Tieni gli spazi all'inizio delle righe.

```
(PARI) seq(n)={my(T=vector(n+1)); T[2]=1;
  for(a=0, n-1, for(b=0, n-1-a, if(a+b>1, for(k=a+b+1, n, T[k]+=y^a*T[k-a-b+1]))));
  vector(n, k, if(k==1, 1, sum(i=0, poldegree(T[k]), if(i<k, 1, -1)*polcoef(T[k], i))))} \\ ~~~~
```

### KEYWORD

Oggi `nonn,more`. «more» chiede altri termini, e adesso ci sono.

```
nonn
```

### EXTENSIONS

Restano le due righe di oggi, quelle di Sloane e di Irvine. Aggiungi sotto:

```
a(14)-a(34) from ~~~~
```

La correzione del commento qui non serve, perché è già firmata al suo posto.

Le quattro tildi `~~~~` diventano da sole il tuo nome e la data.

## Sul sito, passo per passo

Sono gli stessi passi di A290667. Le pagine che si vedono solo dopo il login non le ho viste.

1. Apri https://oeis.org/A007835. Se i dati non finiscono più con 11544, o se sotto c'è il link «draft edits», fermati e dimmelo: qualcun altro ha messo mano alla voce.
2. Clicca «login» in alto a destra ed entra con l'account di A290667.
3. Torna su A007835 e clicca «edit», sotto i dati.
4. Compila DATA, COMMENTS, FORMULA, PROG, KEYWORD ed EXTENSIONS, e in LINKS la riga di Menon. Poi clicca «Save changes».
5. Clicca di nuovo «edit». In LINKS clicca «I want to upload a supporting file», spunta «This is a b-file» e scegli `b007835.txt`. Clicca «Save changes» e controlla il link.
6. Rileggi la bozza: devono essere cambiati solo i 7 campi e STATUS, che passa da sé a «editing», e i disegni in COMMENTS devono essere quelli di prima. Apri il link di Menon e quello del b-file. Nel b-file ricarica la pagina: l'ultima riga deve essere `100 79030184760319694564`. Se trovi un errore correggi con «edit», non con «I want to undo these changes»: può cancellare tutta la bozza.
7. La nota per gli editor è facoltativa, ma spiegare perché 23 diventa 21 può risparmiarti una domanda. Nel riquadro «Discussion of this draft» basta il conto: `27 - (1+1+2+1+1) = 21`, cioè gli alberi meno i doppioni elencati nel commento. Quello che si scrive lì è pubblico e resta.
8. Clicca «These changes are ready for review by an OEIS Editor». Finché non lo fai nessuno guarda la bozza.

## Dopo

- Fino all'approvazione la voce pubblica non cambia: la tua bozza è su https://oeis.org/draft/A007835.
- Gli editor scrivono in «Discussion of this draft» e ti arriva una mail. Rispondi in quel riquadro, non alla mail, con parole tue: incollare testo di un'AI è vietato. Puoi scrivere in italiano e usare un traduttore normale, che OEIS consiglia al posto dell'AI.
- Per correggere: dalla bozza «edit», «Save changes» e, quando hai risposto a tutte le domande degli editor, di nuovo il passo 8.
- Un account nuovo di solito ha un posto solo: finché questa modifica non è approvata non puoi proporne altre.

## Se un editor chiede

| Domanda | I fatti |
|---|---|
| Perché è vero? | È il Teorema 1 di Menon, p. 64, con la dimostrazione alle pp. 64-66. Che le coppie di un albero rispettino le condizioni si vede subito: gli archi sono n-1 e ognuno conta una volta nelle entrate e una nelle uscite. Il contrario si dimostra per induzione, togliendo una foglia. Menon scrive prima le uscite e poi le entrate, ma le condizioni sono le stesse. La dimostrazione completa in italiano è in `dimostrazione.md`: in inglese riscrivila con parole tue. |
| Non è già di Hakimi? | La [recensione su zbMATH](https://zbmath.org/3241111) dice che i risultati di Menon sono casi particolari di quelli di Hakimi (1962 e 1965). Dai titoli, il lavoro del 1962 è sui grafi non orientati e [quello sui grafi orientati](https://doi.org/10.1016/0016-0032(65)90340-6) è del 1965, quindi dopo Menon. I due articoli di Hakimi non li ho letti. |
| Le coppie uguali contano? | Sì, lo dicono i numeri: senza ripetizioni a(7) sarebbe 119, in DATA è 124. Nel commento di Hickerson gli esempi con n = 3 scrivono le coppie uguali una volta sola, quelli con n = 5 le ripetono. |
| E a(1)? | Un nodo solo ha la coppia (0,0), che il teorema esclude. Per questo la formula parte da n >= 2 (per n = 1 darebbe 0) e nel programma `k==1` è a parte. |
| Come funziona il programma? | Non costruisce alberi: sceglie solo i nodi con almeno due archi, perché a quel punto le foglie sono obbligate. In `T[k]` il numero davanti a y^i dice quante scelte danno k nodi in tutto e hanno i entrate. Si parte da due foglie, `T[2]=1`, e un nodo (a,b) aggiunge a+b-1 nodi e a entrate. L'ultima riga somma le scelte con meno di k entrate e toglie le altre, che sono tante quante quelle con troppe uscite. Riga per riga è in `NOTA.md`. |
| Che limiti ha? | Sulla pagina web di PARI 100 termini in circa 2 secondi e 200 in 23, senza errori di memoria. Per 1000 ci vorrebbero ore: è una stima, non l'ho provato. Non è stato provato nemmeno su un PARI installato. |
| Con cosa hai calcolato il b-file? | Con un programma Python, `prototipo/a_formula.py`. Un secondo programma Python e quello PARI della voce danno gli stessi 100 termini. OEIS chiede, se possibile, di mettere il programma in testa al b-file: qui non c'è, come non c'era in quello di A290667. |
| Hai usato l'AI? | La verità. La dimostrazione l'hai fatta tu, e il teorema era già di Menon (1964). Claude ha scritto i programmi, fatto i controlli e la ricerca in letteratura, steso il testo della dimostrazione dopo la tua spiegazione, scritto la formula in simboli e preparato il testo dei campi. |
