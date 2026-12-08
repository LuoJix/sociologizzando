# Capitolo 7: dire poco

Questa cartella serve a rifare i due strumenti del capitolo 7: il generatore, che parte dai testi e chiede loro che cosa ripetono, e il dizionario delle parole prezzemolo, che parte da un elenco e ne misura il peso.

Contiene:

- `Prepara i collegamenti.html`, la pagina che prepara i tre collegamenti allo strumento Sintagmi di Voyant;
- `Espressioni ripetute.xlsx`, il foglio elettronico che riceve i tre elenchi di Voyant e tiene le espressioni presenti in tutti e tre i documenti;
- `espressioni-2026.csv`, le 240 espressioni dei tre Piani nazionali della prevenzione, con le mie risposte alla domanda «è una formula?»;
- `espressioni-psn.csv`, le 77 espressioni dei tre Piani sanitari nazionali, con le mie risposte;
- `tavola-2026.csv`, la tavola del Generatore 2026;
- `parole-prezzemolo.csv`, le 35 parole prezzemolo con le loro forme, e `Parole prezzemolo - riga per Voyant.txt`, la stessa lista scritta come riga di ricerca, pronta da incollare;
- quattro programmi in Python, per chi programma: `estrai_psn.py`, `ricorrenti.py`, `genera.py`, `conta_prezzemolo.py`.

Tutti i file `.csv` si aprono con un foglio elettronico; in LibreOffice, come separatore, il punto e virgola.

## I testi

I tre Piani nazionali della prevenzione sono quelli del capitolo 2: il LEGGIMI della cartella `capitolo-2` dice dove scaricarli e come ricavarne il testo.

I tre Piani sanitari nazionali servono a due cose del capitolo: il confronto fra due generi e il conteggio delle parole prezzemolo sui sei piani. Come i Piani della prevenzione, non ci sono qui: si scaricano.

| Piano | Pagine | Indirizzo |
|---|---:|---|
| 1998-2000 | 100 | <https://old.regione.sardegna.it/documenti/1_26_20050308112147.pdf> |
| 2003-2005 | 95 | <https://extranet.who.int/countryplanningcycles/sites/default/files/planning_cycle_repository/italy/c_17_pubblicazioni_654_allegato.pdf> |
| 2006-2008 | 100 | <https://web.archive.org/web/2007id_/http://www.ministerosalute.it/resources/static/primopiano/316/PSN_2006_08_28_marzo.pdf> |

Indirizzi controllati il 7 dicembre 2026. Sono copie prese fuori dal sito del Ministero: la prima sul vecchio sito della Regione Sardegna, la seconda nell'archivio dei piani nazionali tenuto dall'Organizzazione mondiale della sanità, la terza è il file del vecchio sito del Ministero conservato dalla Wayback Machine, l'archivio di Internet. Il piano 2006-2008 è la versione del 28 marzo 2006; il piano fu approvato con il decreto del 7 aprile 2006. Vale la terza regola del capitolo 2: se si trova la copia del Ministero, la si confronta con questa.

Dai PDF al testo si fanno i passi del capitolo 2, con una differenza: qui si tolgono anche le **testatine**, le righe che ripetono il titolo in cima a ogni pagina. Nel piano 1998-2000 la riga «Piano Sanitario Nazionale» compare da sola 97 volte; senza toglierla, diventerebbe l'espressione più ripetuta del piano. Ecco che cosa si toglie:

| Piano | Il testo comincia con | Testatine tolte |
|---|---|---|
| 1998-2000 | La salute è un bene fondamentale per la persona | Ministero della sanità; Piano Sanitario Nazionale; GLI OBIETTIVI DI SALUTE; LE STRATEGIE PER IL CAMBIAMENTO |
| 2003-2005 | Il primo Piano Sanitario Nazionale dopo il cambiamento | La promozione della salute; I nuovi scenari e i fondamenti del SSN; Gli obiettivi strategici |
| 2006-2008 | 1. INTRODUZIONE | nessuna |

Prima della riga d'inizio stanno il frontespizio e l'indice; nel 2003-2005 anche la presentazione firmata dal ministro, che è una lettera e non il piano. Se la riga d'inizio compare due volte, vale la seconda: la prima sta nell'indice. Si tolgono anche le righe con il solo numero di pagina. Il programma `estrai_psn.py` fa tutto da sé.

## La pagina dei collegamenti

`Prepara i collegamenti.html` si apre con un doppio clic, nel browser, e funziona come quella del capitolo 6: si caricano in Voyant i tre documenti, si copia l'indirizzo della barra del browser, lo si incolla nella pagina e si fa clic su **Prepara**. La pagina dà tre collegamenti, **Documento 1**, **Documento 2** e **Documento 3**, uno per documento, nell'ordine in cui sono stati caricati. Nel libro sono i piani 2014-2018, 2020-2025 e 2026-2031.

Ogni collegamento chiede allo strumento Sintagmi l'elenco completo delle espressioni di due-cinque parole che compaiono almeno tre volte in quel documento, come testo con le colonne separate da tabulazioni. Si chiede un documento per volta perché la colonna di Voyant con i conteggi di tutti i documenti insieme non è affidabile: nella mia prova dava 0 a «luoghi di lavoro» nel piano 2014-2018, dove l'espressione compare 8 volte.

## Il foglio

`Espressioni ripetute.xlsx` è fatto per LibreOffice Calc e si apre anche con Excel e Numbers. Ha sette linguette:

- **Istruzioni**: i passi, in breve;
- **Le espressioni**: i controlli e l'elenco delle espressioni comuni ai tre documenti, numerate, con le volte in ciascuno, e una colonna gialla per la risposta «è una formula?»;
- **Documento 1**, **Documento 2**, **Documento 3**: qui si incollano i tre elenchi, ciascuno dalla cella A1;
- **Elenco**: i calcoli. Ogni espressione del Documento 1 è cercata negli altri due, se ne prendono la prima e l'ultima parola, e si decide se tenerla;
- **Parole vuote**: le 98 parole con cui un'espressione non può cominciare né finire. Se ne possono aggiungere in fondo.

Un'espressione si tiene se compare almeno tre volte in ciascun documento e se la prima e l'ultima parola sono piene: non fra le parole vuote, e di almeno tre lettere. L'elenco segue l'ordine del Documento 1, dalla più frequente. Il foglio legge 8.000 righe del Documento 1 e 30.000 degli altri due: conviene che il Documento 1 sia il più corto.

Le celle con il fondo verde chiaro sono calcolate e non si scrivono a mano. Le celle gialle si possono scrivere. Prima di scrivere le risposte conviene copiare l'elenco in un foglio nuovo, con **Incolla speciale** e i soli valori: così le risposte restano accanto alla loro espressione anche se poi si cambiano gli elenchi incollati.

### I quattro controlli

Stanno in cima alla linguetta Le espressioni. I primi tre guardano i dati incollati, e devono dare OK prima di leggere l'elenco.

1. **Elenchi incollati**: deve essere 3. Ogni elenco comincia con la sua riga dei titoli, con *Frequency* nella cella A1. Se il valore è più basso, un elenco manca, oppure è stato incollato in una cella diversa da A1: si cancella il contenuto di quella linguetta e si incolla di nuovo, dopo aver fatto clic su A1.
2. **Espressioni spezzate in più colonne**: deve essere 0. Se non lo è, nella finestra Importazione testo era scelto un altro separatore oltre alla Tabulazione, di solito lo Spazio, e le parole delle espressioni sono finite in colonne diverse. Si cancella il contenuto della linguetta e si incolla di nuovo, con la sola Tabulazione.
3. **Righe oltre quelle che il foglio legge**: deve essere 0. Se non lo è, un documento è troppo lungo per il foglio. Si ricarica in Voyant mettendo per primo il documento più corto; se non basta, si usa il programma `ricorrenti.py`, che non ha limiti.
4. **Espressioni trovate**: con i testi del libro sono 275, e accanto compare «uguale al libro». Con altri documenti il numero è un altro, e compare «diverso dal libro: normale se i documenti sono tuoi».

Con i testi del libro le righe incollate sono 4.931, 22.572 e 17.848, e i controlli danno OK, OK, OK e «uguale al libro».

### Le 275 del foglio e le 240 del libro

Il capitolo dice che le espressioni presenti almeno tre volte in tutti e tre i piani sono 275 e che, tolti i pezzi di espressioni più lunghe, ne restano 240. Le 275 sono quelle del foglio, con Voyant; le 240 sono quelle del programma `ricorrenti.py`, e sono le espressioni su cui ho risposto alla domanda «è una formula?» (`espressioni-2026.csv`).

Delle 240 del programma, 239 sono anche nel foglio. Manca «sicurezza delle strade», che nei testi copiati a mano su cui ha lavorato Voyant compare meno di tre volte in un piano. Le 36 espressioni del foglio che il programma non ha sono quasi tutte di tre tipi:

- **pezzi di espressioni più lunghe**, come «salute in tutte» e «tutte le politiche» dentro «salute in tutte le politiche», «organizzazione mondiale» dentro «organizzazione mondiale della sanità», «stress lavoro» dentro «stress lavoro correlato». Il programma toglie un pezzo quando sta quasi sempre dentro un'espressione più lunga dello stesso elenco: almeno 8 volte su 10. A mano si scartano a vista;
- **parole separate da un numero**, come «età anni» («età 18-69 anni»), «circa milioni», «art d lgs» («art. 7 d.lgs.»): Voyant salta i numeri e unisce le parole; il programma le tiene separate, perché le cifre di solito separano le celle di una tabella;
- **pezzi di indirizzi web** rimasti nei testi copiati a mano, come «who int».

Due, «salute animale» e «terapeutico assistenziali», dipendono invece, come «sicurezza delle strade», dalle piccole differenze fra i testi copiati a mano e quelli del programma: nei testi del programma compaiono solo due volte nel piano 2014-2018.

Chi lavora senza programmi arriva quindi a un elenco vicino alle 240, non uguale. Per il generatore la differenza non conta: le formule si scelgono leggendo, e i pezzi e le espressioni con i numeri non lo sono quasi mai.

## Le espressioni e le risposte

`espressioni-2026.csv` ha una riga per ognuna delle 240 espressioni: le volte in ogni piano, nei testi del capitolo 2, e nella colonna `formula` la mia risposta, Sì o No, data con le tre prove del capitolo (suona bene, non dice che cosa si fa, si può spostare). I Sì sono 41. Due risposte sono state corrette dopo aver riletto insieme le espressioni gemelle: «livello nazionale» e «livello internazionale» avevano un No, mentre «livello regionale» e «livello centrale» avevano un Sì. La colonna `nota` lo dice.

`espressioni-psn.csv` fa lo stesso per i tre Piani sanitari nazionali: 77 espressioni, 30 Sì. Due risposte sono state corrette dopo aver riletto insieme le espressioni gemelle, come racconta il capitolo: «livello locale» e «pubblici e privati» avevano un Sì, mentre le loro gemelle («livello regionale», «livello nazionale», «pubbliche e private») avevano un No. Una terza, «luoghi di lavoro», è passata a No dopo la verifica dei fatti: nomina un luogo, e il capitolo la usa proprio come esempio di espressione che non è una formula. La colonna `nota` lo dice.

Dal confronto dei due file vengono i numeri del capitolo:

- le formule comuni ai due generi, Sì in tutti e due i file, sono cinque: «fattori di rischio», «linee guida», «migliorare la qualità», «operatori sanitari», «stili di vita»;
- le formule dei soli Piani sanitari, Sì su espressioni che nei Piani della prevenzione non tornano in tutti e tre, sono 16, da «livelli essenziali di assistenza» a «liste di attesa» e «prestazioni sanitarie»;
- le formule dei soli Piani della prevenzione sono 33, da «portatori di interesse» a «buone pratiche» e «ciclo di vita».

Le formule pesano di più fra le espressioni dei Piani sanitari: 30 su 77, il 39 per cento, contro 41 su 240, il 17 per cento.

Le stesse espressioni giudicate due volte, una per genere, non hanno sempre la stessa risposta: 39 sono in tutti e due i file, e su 12 ho risposto in modo diverso. Per esempio «promozione della salute» e «sanità pubblica» hanno un Sì nei Piani sanitari e un No nei Piani della prevenzione. Ho tenuto le risposte così: fra un genere e l'altro l'uso di un'espressione può cambiare.

## La tavola

`tavola-2026.csv` ha una riga per ogni casella: la riga e la colonna della tavola, il pezzo come si legge nella frase (`frammento`) e la formula da cui viene (`espressione`). Le colonne da 1 a 7 sono quelle della tavola del capitolo; la colonna G contiene le sei chiuse con «con particolare attenzione», che si aggiungono in fondo alla frase.

Le caselle vengono dalle 41 formule, e ogni formula compare una volta sola; «particolare attenzione» è l'attacco fisso della colonna G. Ne ho usate 37: restano fuori «corretti stili» e «stili di vita», che ripeterebbero «l'adozione di stili di vita salutari», e «livello nazionale» e «livello internazionale», diventate Sì quando la tavola era già fatta: la colonna 6 ha già due livelli. Le parole di raccordo prese dai piani sono «salutari», «la pratica regolare» (nei piani segue «di un'attività fisica»; «dell'» è mio), «la preparazione e», «in termini di», «il miglioramento dell'»; quelle aggiunte da me sono «secondo le», «per ridurre», «a fronte dell'», «l'attuazione del», «la valutazione degli».

Le frasi possibili sono 6⁷ = 279.936; con la chiusa della colonna G, sei volte tante, 1.679.616.

La tavola del 1980 di Marchi e Morosini non è qui, perché è un lavoro loro: la si legge nella pagina di Franco Bampi conservata dalla Wayback Machine, all'indirizzo citato nelle Fonti del capitolo.

## Le parole prezzemolo

`parole-prezzemolo.csv` ha due colonne: la parola e le sue forme, separate dalla barra verticale. `Parole prezzemolo - riga per Voyant.txt` è la stessa lista scritta come riga di ricerca: si apre con un editor di testo, si seleziona tutto, si copia e si incolla nella casella di ricerca dello strumento Parole del Documento. È lunga 1.049 caratteri, e la casella la regge.

La riga segue le regole del capitolo: le parole separate da virgole, le forme di una stessa parola unite dalla barra verticale, le espressioni fra virgolette, l'apostrofo scritto come uno spazio (`"portatori d interesse"`). Per aggiungere una parola, la si scrive allo stesso modo in fondo alla riga, dopo una virgola.

Nella tabella di Voyant la colonna Relativa dà le volte per milione di parole, con la virgola all'inglese per le migliaia: «2,699» vuol dire 2.699 per milione, cioè 2,7 ogni mille parole.

### Da dove vengono i numeri del capitolo

Tutti i numeri vengono dal programma `conta_prezzemolo.py` sui sei piani. Sui tre Piani della prevenzione copiati a mano, Voyant con la riga di ricerca e il programma danno gli stessi conteggi per tutte le 35 parole.

- **Qualità e integrazione.** Nel piano sanitario 1998-2000 le parole prezzemolo contate sono 256: «qualità» 83 e «integrazione» 56, insieme 139, il 54 per cento.
- **Equità.** Da 4 volte nel piano 2014-2018 a 124 nel 2020-2025 e 230 nel 2026-2031. Il capitolo 6, nel suo LEGGIMI, dice quanta parte viene dallo schema del documento.
- **Le parole arrivate.** Le dieci parole sono governance, empowerment, stakeholder, buone pratiche, advocacy, accountability, capacity building, resilienza, vision e sostenibilità, con le loro forme. Nei tre Piani sanitari compaiono 0, 2 e 18 volte, 20 in tutto: 0,00, 0,05 e 0,36 ogni mille parole. Nei tre Piani della prevenzione 87, 293 e 292 volte: 1,91, 2,73 e 3,45 ogni mille parole.
- **Due parole che crescono.** «Strategico», con le sue forme, passa da 31 volte nel piano 2014-2018 a 205 nel 2026-2031. «Efficientamento» compare 1, 2 e 1 volte nei Piani della prevenzione, mai nei Piani sanitari.
- **Roadmap** compare una volta sola nei sei piani, nel 2014-2018.

## Che cosa resta della tavola del 1980

Il capitolo dice che le espressioni della tavola del 1980 nei documenti di oggi quasi non ci sono più. Il conto è questo. Da ogni pezzo della tavola si prendono tutti i suoi pezzi di almeno due parole che cominciano e finiscono con una parola piena, 222 in tutto, e li si cerca nei sei piani, facendo vincere il pezzo più lungo. Ogni mille parole se ne trovano 0,43, 0,27 e 0,34 nei Piani sanitari e 0,29, 0,27 e 0,15 nei Piani della prevenzione: 95 occorrenze in tutto nei sei piani, e 42 sono «diversi livelli», l'espressione che si trova in tutti. Vengono poi «coinvolgimento attivo» e «quadro normativo», 8 volte ciascuna, e «sistema integrato», 6.

## Per chi usa Python

I quattro programmi si usano dalla cartella `capitolo-7`, e scrivono i loro file lì, accanto ai programmi. Serve Python 3, senza pacchetti aggiuntivi; per `estrai_psn.py` anche `pdftotext`, che si installa come dice il LEGGIMI del capitolo 2. Le parole si dividono come in Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere. Maiuscole e minuscole non contano.

**`estrai_psn.py`** ricava i testi dei tre Piani sanitari. I PDF vanno nella cartella `pdf/`, accanto al programma, con i nomi `PSN_1998-2000.pdf`, `PSN_2003-2005.pdf` e `PSN_2006-2008.pdf`. Il programma fa i passi della sezione «I testi» e scrive i file nella cartella `testi-psn/`. Deve dire:

```
PSN_1998-2000: tolte le prime 136 righe e 409 testatine o numeri di pagina; 30.003 parole
PSN_2003-2005: tolte le prime 253 righe e 188 testatine o numeri di pagina; 36.547 parole
PSN_2006-2008: tolte le prime 199 righe e 100 testatine o numeri di pagina; 50.425 parole
```

**`ricorrenti.py`** è il primo passo di un generatore: trova le espressioni di due-cinque parole presenti almeno tre volte in ciascuno dei documenti di una cartella, che cominciano e finiscono con una parola piena, e toglie quelle che stanno quasi sempre dentro un'espressione più lunga dello stesso elenco (almeno 8 volte su 10). Le parole separate da una cifra o da una riga vuota non formano un'espressione. Scrive `ricorrenti.csv`, dalla più frequente, contando ogni mille parole.

- `python3 ricorrenti.py` lavora sui tre Piani della prevenzione, in `../capitolo-2/testi`, e deve dire: «Espressioni presenti almeno 3 volte in ciascuno: 269; tolte quelle quasi sempre dentro una più lunga, ne restano 240.» Sono le espressioni di `espressioni-2026.csv`;
- `python3 ricorrenti.py testi-psn --uscita ricorrenti-psn.csv` lavora sui Piani sanitari: 83, e ne restano 77, quelle di `espressioni-psn.csv`;
- `python3 ricorrenti.py <cartella>` lavora sui file `.txt` di qualunque cartella, anche con più di tre documenti.

**`genera.py`** compone frasi a caso dalla tavola: `python3 genera.py` ne scrive cinque, `python3 genera.py 20` venti; `--attenzione` aggiunge in fondo la chiusa della colonna G; `--seme 7` dà ogni volta le stesse frasi per lo stesso numero; `--tavola <file>` usa la tavola di un altro generatore, scritta come `tavola-2026.csv`.

**`conta_prezzemolo.py`** conta le parole dell'elenco, con tutte le loro forme, in ogni documento. Le forme si cercano intere: «equità» non si conta dentro «iniquità». Stampa la tabella delle volte e scrive `conteggi-prezzemolo.csv`, con le volte e i valori ogni mille parole.

- `python3 conta_prezzemolo.py` lavora sui sei piani, nelle cartelle `../capitolo-2/testi` e `testi-psn`;
- `python3 conta_prezzemolo.py <cartelle> --elenco <file>` usa altre cartelle e un altro elenco, scritto come `parole-prezzemolo.csv`.

Sui testi del capitolo 2 e su quelli di `estrai_psn.py` le parole dei sei documenti sono 45.478, 107.391, 84.552, 30.003, 36.547 e 50.425, e le volte sono quelle della sezione sulle parole prezzemolo.
