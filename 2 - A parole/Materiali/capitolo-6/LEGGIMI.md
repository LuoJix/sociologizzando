# Capitolo 6: contare e confrontare

Questa cartella serve a contare il dizionario intero nei tre piani, come nel capitolo 6, con Voyant e un foglio elettronico oppure con un programma.

Contiene:

- `Prepara i collegamenti.html`, la pagina che prepara i due collegamenti a Voyant;
- `Dizionario in Voyant.xlsx`, il foglio elettronico che riceve i conteggi di Voyant e fa il resto;
- `conta_dizionario.py`, un programma in Python che fa lo stesso conteggio sui testi, per chi programma.

I passi sono quelli del capitolo: si caricano i piani in Voyant, si preparano i collegamenti con la pagina, si incollano le due pagine di Voyant nel foglio, si leggono i risultati. Qui sotto ci sono i dettagli che il capitolo lascia fuori.

## La pagina dei collegamenti

`Prepara i collegamenti.html` si apre con un doppio clic, nel browser, e funziona anche senza rete: il dizionario sta dentro la pagina. Si incolla l'indirizzo che Voyant mostra nella barra del browser dopo aver caricato i testi, e si fa clic su **Prepara**. La pagina ne ricava due cose: il server, cioè il sito voyant-tools.org oppure Voyant Server sul proprio computer (un indirizzo che comincia con `127.0.0.1` o `localhost`), e il codice del corpus, quello che segue `corpus=`. Se l'indirizzo non contiene `corpus=`, la pagina lo dice: di solito vuol dire che si è copiato l'indirizzo prima che Voyant finisse di caricare i testi.

I collegamenti chiedono a Voyant lo strumento Parole del Documento, con tutte le forme del dizionario, e la risposta come testo con le colonne separate da tabulazioni. Le forme sono scritte secondo tre regole, le stesse che servono a chi scrive la riga di ricerca a mano:

- **le espressioni di più parole vanno fra virgolette**: senza, Voyant cerca le parole una per una e ne somma i conteggi;
- **l'apostrofo e il trattino diventano spazi**: con i Limiti di parola semplici (capitolo 2) Voyant divide le parole proprio lì, e «qualità dell'aria» si cerca come `"qualità dell aria"`;
- **le forme a zero non compaiono**: Voyant scrive solo le combinazioni di forma e documento che ha trovato almeno una volta.

I collegamenti sono due perché un indirizzo con tutte le 377 forme è troppo lungo: Voyant risponde con un errore (*Request header is too large*, cioè «la richiesta è troppo grande»). La prima metà ha 189 forme, la seconda 188.

## Il foglio

`Dizionario in Voyant.xlsx` è fatto per LibreOffice Calc e si apre anche con Excel e Numbers. Ha cinque fogli:

- **Istruzioni**: i passi, in breve;
- **Risultati**: i controlli, le parole di ogni piano, le occorrenze di ogni categoria e le volte ogni mille parole, il confronto con il libro, e i raggruppamenti della tabella del capitolo (tutti i prerequisiti, l'ambiente, i prerequisiti sociali ed economici, l'equità, gli stili di vita);
- **Incolla qui**: le due pagine di Voyant, nelle colonne da A a H. Le colonne J e K sono calcolate;
- **Dizionario**: una riga per forma, con quanto Voyant l'ha trovata in ogni piano, quanto togliere perché sta dentro forme più lunghe, e il netto;
- **Contenute**: le 177 coppie di forma contenuta e forma che la contiene, con il netto del contenitore.

Le celle con il fondo verde chiaro sono calcolate e non si scrivono a mano. Le celle gialle si possono scrivere.

**Il netto.** A ogni forma il foglio toglie il netto di tutte le forme più lunghe che la contengono, cominciando dalle più lunghe. Il capitolo fa l'esempio di «ambienti» nel 2020-2025: Voyant la trova 106 volte, 47 stanno dentro tre espressioni più lunghe, e il netto è 59. Si tolgono i netti, e non i conteggi di Voyant, perché una forma può stare dentro due espressioni che stanno a loro volta dentro una terza: «sostenibilità» sta in «sostenibilità ambientale» e in «politiche di sostenibilità», che stanno tutte e due in «politiche di sostenibilità ambientale». Togliendo i conteggi grezzi, le occorrenze dell'espressione più lunga si toglierebbero due volte.

La sottrazione funziona perché nel dizionario nessuna forma si accavalla a un'altra senza contenerla: lo controlla il programma della cartella `capitolo-4`. Un accavallamento non risolto, come quello del sale prima della bozza 5, fa contare due volte la stessa occorrenza.

## I quattro controlli

Stanno in cima al foglio Risultati. I primi tre guardano i dati incollati, e devono dare OK prima di leggere i numeri.

1. **Metà incollate**: deve essere 2. Ogni metà comincia con la sua riga dei titoli, con *Term* nella colonna B. Se il valore è 1, manca una metà: si apre il suo collegamento e la si incolla nella prima riga vuota. Se è 3 o più, una metà è stata incollata due volte: si cancella il contenuto del foglio Incolla qui, colonne da A a H, e si incollano di nuovo le due metà.
2. **Righe incollate che non sono nel dizionario**: deve essere 0. Se non lo è, una forma della pagina di Voyant non corrisponde a nessuna forma del dizionario: di solito vuol dire che i collegamenti sono stati preparati con un'altra versione della pagina. La colonna K del foglio Incolla qui mostra 0 accanto alle righe che non tornano.
3. **Netti negativi**: deve essere 0. Un netto negativo vuol dire che si è tolto più di quanto Voyant aveva trovato. Succede quando manca una parte dei dati, per esempio se una delle due pagine non è stata copiata per intero: si ricopia, selezionando tutto con Ctrl+A.
4. **Categorie diverse dal libro**: con i testi del libro è 0, e accanto compare «uguale al libro». Con testi copiati da sé compare «diverso dal libro: normale se i testi sono tuoi»: un taglio un po' diverso del frontespizio o dell'indice sposta qualche occorrenza. In questo caso si scrivono nelle tre celle gialle, sotto i controlli, le parole di ogni piano, come le dà il Sommario di Voyant (capitolo 3). Di partenza ci sono quelle dei testi del libro: 45.601, 107.796 e 85.210.

Sui testi del libro i quattro controlli danno OK, OK, OK e «uguale al libro», e la tabella del capitolo esce cifra per cifra. Le parole del 2014-2018 sono 45.601, quelle contate dal programma in Python: il Sommario di Voyant ne dice 45.600, e la differenza non cambia nessuna cifra.

## Da dove vengono due frasi del capitolo

**«Meno di tre decimi ogni mille parole».** Il capitolo dice che le correzioni del dizionario, dopo la lettura nel contesto, hanno spostato i numeri di meno di tre decimi ogni mille parole. Il conto è questo. Sui testi estratti con `pdftotext` (capitolo 2), la bozza 3, la prima senza forme da leggere, e la bozza 7 danno, ogni mille parole: tutti i prerequisiti 6,05, 11,42 e 10,16 contro 5,96, 11,18 e 9,89; gli stili di vita 5,67, 7,16 e 8,92 con tutte e due. La differenza più grande è 0,27, nel piano 2026-2031, e viene quasi tutta dall'ambiente, soprattutto dalla regola rovesciata di «sostenibilità». Per rifare il confronto, si dà al programma il dizionario della bozza 3: `python3 conta_dizionario.py ../capitolo-2/testi ../capitolo-4/bozze/dizionario-bozza3.csv`.

**«Lo schema del documento».** Il capitolo dice che nel piano 2026-2031 «equità» compare 230 volte, 49 da sola su una riga e 26 dentro «per la strategia equità». Un'altra formula che si ripete è «gruppo di lavoro equità», 14 volte. Nel piano 2020-2025, per confronto, la parola compare 124 volte, 12 da sola su una riga.

## Un dizionario diverso

Il foglio e la pagina sono costruiti per il dizionario del libro: la pagina contiene le sue 377 forme, e il foglio l'elenco delle sue forme contenute in altre. Con un dizionario proprio ci sono due strade.

**Senza programmare**, se il dizionario ha poche decine di forme, si fa come il capitolo 7 per le parole prezzemolo. Si scrive la riga di ricerca a mano, con le tre regole di sopra, la si incolla nella casella di ricerca dello strumento Parole del Documento e si esportano i dati come nel capitolo 5: icona per esportare, **export all available data as tab separated values (text)**. Il file si apre in un foglio nuovo di LibreOffice Calc. Poi, per ogni forma che sta dentro una forma più lunga del dizionario, si scrive in una cella la sottrazione, come nell'esempio di «ambienti»: il conteggio di Voyant meno il netto delle forme più lunghe che la contengono. Infine si somma per categoria e si divide per le parole di ogni piano. Le coppie di forme contenute si trovano scorrendo le forme di più parole, come per gli accavallamenti nel capitolo 4.

**Con Python** il foglio non serve. `controlla_dizionario.py`, nella cartella `capitolo-4`, controlla il dizionario prima di usarlo; `conta_dizionario.py`, qui, lo conta. Tutti e due accettano qualunque dizionario scritto come `dizionario.csv`: tre colonne, categoria, forma e regola, separate dal punto e virgola. Le categorie possono avere qualunque nome. La tabella stampata raggruppa come il libro: P per i prerequisiti, S per gli stili di vita, P6, P7 e P10 per l'ambiente; con categorie proprie si guarda `conteggi.csv`.

## Per chi usa Python

`conta_dizionario.py` legge i file di testo di una cartella e, per ciascuno:

1. legge le parole come Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere, e apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano;
2. cerca le forme del dizionario facendo vincere l'espressione più lunga: le parole di «ambienti di vita» si contano una volta sola, nell'espressione, e non anche in «ambienti». È la stessa regola che il foglio applica con i netti;
3. somma le occorrenze per categoria, separando le forme che si contano da quelle escluse, e le divide per le parole del testo.

Stampa la tabella del capitolo e scrive `conteggi.csv`, con tutte le categorie, da aprire con un foglio elettronico (separatore punto e virgola). Serve Python 3, senza pacchetti aggiuntivi.

**Come si usa.** Dalla cartella del programma:

- `python3 conta_dizionario.py` conta `../capitolo-4/dizionario.csv` nei testi scritti dal programma del capitolo 2, in `../capitolo-2/testi`;
- `python3 conta_dizionario.py <cartella>` usa i file `.txt` di un'altra cartella, per esempio quelli copiati a mano come nel capitolo 2;
- `python3 conta_dizionario.py <cartella> <dizionario>` usa un altro dizionario, per esempio una bozza precedente o il proprio.

**Che cosa si deve vedere.** Sui testi del programma del capitolo 2, estratti con `pdftotext`:

```
                                                 PNP_2014-2018   PNP_2020-2025   PNP_2026-2031
Parole del documento                                    45.478         107.391          84.552
Prerequisiti, tutti                                       5,96           11,18            9,89
  di cui l'ambiente                                       4,84            7,73            5,16
  di cui i prerequisiti sociali ed economici              1,12            3,45            4,73
Stili di vita, tutti                                      5,67            7,16            8,92
```

Sui testi copiati a mano su cui conta il libro il programma dà la tabella del capitolo cifra per cifra: 5,94, 11,17 e 9,85 per tutti i prerequisiti; 4,82, 7,72 e 5,14 per l'ambiente; 1,12, 3,45 e 4,71 per i prerequisiti sociali ed economici; 5,66, 7,14 e 8,86 per gli stili di vita. Le differenze fra i due modi di estrarre il testo sono di poche occorrenze per piano, al massimo tre, come dice il capitolo: al massimo 0,06 ogni mille parole.
