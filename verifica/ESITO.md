# Verifiche su A007835 (23/12/2026)

a(n) = numero di insiemi di coppie (archi che entrano, archi che escono) che si ottengono dagli alberi orientati con n nodi. L'ordine non conta, le ripetizioni sì.
Formula controllata: per n ≥ 2, a(n) è il numero di insiemi di n coppie diverse da (0,0) in cui le entrate sommano a n-1 e le uscite sommano a n-1. Per n = 1 il valore è 1 a parte.

La formula si regge su un fatto: ogni insieme di coppie così viene davvero da un albero. È un teorema di V. V. Menon (1964), e la dimostrazione è in `dimostrazione.md`. Qui sotto lo chiamo «il fatto».

**Tutti i controlli tornano.**

| Script | Cosa fa | Fin dove | Dà per buono il fatto? | Esito |
|---|---|---|---|---|
| `c_secondo_metodo.py` | Ricalcola la formula per un'altra strada, senza il codice di `a_formula.py` | n = 1..100 | sì | Uguale alla formula in tutti i 100 valori, e a OEIS nei 13 pubblicati |
| `d_foglie.py` (usa `Foglie.java`) | Parte da un arco solo e attacca una foglia alla volta in tutti i modi, tenendo solo gli insiemi di coppie: così li trova tutti senza elencare gli alberi | n = 1..26 | no | Uguale alla formula |
| `e_costruzione.py` | Esegue alla lettera la dimostrazione: da ogni insieme di coppie costruisce l'albero, poi controlla a parte che sia un albero e che abbia proprio quelle coppie | tutti gli insiemi per n = 2..17, più 5.060 prove a caso con n = 20, 50, 100, 300 e 1000 | no, lo mette alla prova | Riesce sempre |
| `f_bfile.py` | Crea `b007835.txt` (con `python f_bfile.py scrivi`) e lo controlla riga per riga rileggendolo dal disco | n = 1..100 | sì | Formato giusto, numeri uguali al secondo metodo |
| `a007835.gp` (nella cartella sopra) | Il programma PARI: la stessa idea di `a_formula.py`, riscritta. Provato sulla pagina web di PARI 2.19.1 | n = 1..100 | sì | Stessi 100 termini del b-file |

## Cosa dicono

- **I conti fino ad a(100) sono giusti.** La formula e il secondo metodo sono due calcoli diversi e danno gli stessi numeri. Il programma PARI non è un terzo metodo: conferma solo di essere scritto bene.
- **Fino a n = 26 il fatto è verificato anche senza dimostrazione.** Ogni albero dà coppie che sommano a n-1, quindi gli insiemi che escono dagli alberi non possono essere più di quelli contati dalla formula. (d) li costruisce partendo dagli alberi e ne trova altrettanti, quindi ci sono tutti. In OEIS i termini si fermano a n = 13.
- **I passi della dimostrazione funzionano quando si eseguono.** In (e) la foglia e la coppia a cui attaccarla si trovano sempre, e l'albero che esce è quello giusto.

## Cosa non dicono

- Da n = 27 in poi la garanzia è la dimostrazione. (c), (f) e il programma PARI danno per buono il fatto: se fosse sbagliato, sbaglierebbero tutti insieme e nello stesso modo.
- (e) prova tutti gli insiemi solo fino a n = 17. Oltre va a caso, quindi può non incontrare un caso raro.
- (d) riconosce i doppioni con un'impronta di 64 bit. Due insiemi diversi con la stessa impronta farebbero contare di meno, mai di più. Dato che i totali sono quelli della formula, non è successo.
- Nessun controllo dice che cosa è già noto. Il fatto lo è, sulla formula per a(n) la ricerca non ha trovato niente: vedi la letteratura in `NOTA.md`.

## Da ricordare per la scheda di invio

- **Il fatto va citato come di Menon (1964), Teorema 1.** I riferimenti completi sono in `dimostrazione.md`.
- **«Insieme» vuol dire con le ripetizioni.** La voce non lo dice chiaramente: negli esempi con n = 3 le coppie uguali sono scritte una volta sola, in quelli con n = 5 sono ripetute. Lo dicono i numeri: senza ripetizioni a(7) sarebbe 119, mentre in OEIS è 124. Un esempio con n = 7, da controllare a mano:
  - (3,0), (1,1), (1,1), (1,0), (0,2), (0,1), (0,1)
  - (3,0), (1,1), (1,0), (1,0), (0,2), (0,2), (0,1)
- **a(1) = 1 va detto a parte.** Un nodo solo ha la coppia (0,0), che la formula esclude: per n = 1 darebbe 0.
- **Il commento «a(5)=23» della voce è sbagliato.** Gli alberi orientati sono 27 e i gruppi elencati in quel commento ne tolgono 6, quindi 21, come nei dati pubblicati.
- OEIS chiede, se possibile, di mettere in testa al b-file (righe con #) il programma usato per calcolarlo. Qui non c'è: i numeri vengono da `a_formula.py`. Nella voce va il programma PARI, che dà gli stessi 100 termini.

## Per rifarli

Dalla cartella `verifica`, con Python (serve `numpy`) e Java:

    python c_secondo_metodo.py
    python d_foglie.py
    python e_costruzione.py
    python f_bfile.py

Durano tra 10 e 25 secondi ciascuno. Le uscite di questa volta sono nella cartella `esiti`.

Per PARI: aprire https://pari.math.u-bordeaux.fr/gpwasm.html, incollare tutto il contenuto di `a007835.gp`, premere «Evaluate with PARI», poi scrivere `seq(31)` e premere di nuovo. Per tutti i 100 termini `seq(100)`: da 2 a 7 secondi. Se una riga dà errore, la pagina dimentica anche quello che è stato definito insieme a quella riga: basta incollare di nuovo il programma.
