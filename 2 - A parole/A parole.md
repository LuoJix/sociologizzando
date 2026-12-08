# I materiali

Accanto al libro ci sono i fogli elettronici, le pagine, gli elenchi e i programmi per rifare tutto il lavoro, con le istruzioni passo per passo. Sono gratuiti e stanno su Zenodo, un archivio pubblico per la ricerca che li conserva in modo permanente, a questo indirizzo:

**<https://doi.org/10.5281/zenodo.24371812>**

L'indirizzo si scrive nella barra del browser, su un computer. Nella pagina che si apre c'è un file compresso (`.zip`) con tutto il contenuto: lo si scarica, e un doppio clic lo apre in una cartella. I materiali di questo libro stanno nella cartella `2 - A parole`, sotto `Materiali`. Si comincia dal file `LEGGIMI.md`, che dice che cosa serve; poi c'è una cartella per ogni capitolo con del lavoro da rifare, da `capitolo-2` a `capitolo-7`, e il testo di quei capitoli dice quale aprire.

Non serve saper programmare: tutto il libro si rifà con un browser, Voyant Tools e un foglio elettronico. I programmi in Python sono una seconda strada, per chi programma. I documenti dell'esempio non sono nei materiali, perché li pubblicano i loro autori: le cartelle `capitolo-2` e `capitolo-7` dicono dove scaricarli.

L'archivio è di tutta la collana Sociologizzando, e contiene anche i materiali degli altri volumi. L'indirizzo porta sempre alla versione più recente, con le eventuali correzioni.

Se l'indirizzo non funzionasse, basta cercare «Sociologizzando» su zenodo.org. Gli stessi materiali sono anche su GitHub, il sito dove si pubblicano i programmi: <https://github.com/LuoJix/sociologizzando>.

# 1. Programmi in parole

*Un'analisi dei programmi elettorali fatta da due amici nel 2003, che cosa le manca per essere rifatta da altri, a chi serve questo libro e che cosa contiene*

Domenica 26 ottobre 2003 in Trentino si votava per il Consiglio provinciale, e per la prima volta si eleggeva direttamente il presidente della Provincia. La prima pagina del quotidiano locale, l'*Adige*, era in gran parte dedicata alle elezioni. Sul lato sinistro, fra gli articoli di commento, c'era un riquadro intitolato «Programmi in parole», con sopra una riga in nero, l'occhiello: «Un'analisi lessicale». Lo firmavamo Graziano Manfrini e io.

Graziano era un amico e un collega, un programmatore esperto, formato sul programma statistico SPSS. Per quell'articolo lavorò su un personal computer, con programmi scritti da lui in dBase III, un programma per gestire archivi di dati molto diffuso negli anni Ottanta e Novanta. Oggi Graziano non c'è più, e questo libro comincia da quel fine settimana passato insieme a contare parole.

L'articolo si apriva così: «Quest'articolo è frutto soprattutto della voglia di divertirsi di due persone legate non solo da amicizia, ma anche dalla passione per le statistiche e per il calcolo automatico». Il divertimento era vero. Ma subito dopo l'articolo diceva anche a che cosa doveva servire: dare agli elettori «ulteriori elementi di conoscenza», per scegliere con più consapevolezza. È lo scopo di questo libro, più di vent'anni dopo, con strumenti che allora non c'erano.

## Che cosa contammo

I documenti erano i programmi delle due coalizioni maggiori, il centrosinistra di Lorenzo Dellai e il centrodestra di Carlo Andreotti. Nel dattiloscritto, in un passo che il giornale tagliò, scrivevamo che l'analisi era stata fatta «nel corso dell'ultimo week-end», e che per questo era «sicuramente ancora superficiale, dal momento che le parole e i numeri devono essere sottoposti a lunghe torture prima che confessino».

Contammo prima di tutto le parole. Il programma del centrosinistra ne aveva 59.217, quasi il doppio di quello del centrodestra, che ne aveva 31.882. Poi le parole diverse, che chiamavamo «termini»: 6.952 e 5.483. Poi tenemmo soltanto le parole che portano significato, cioè i sostantivi, gli aggettivi e i verbi, e su quelle calcolammo le parole più usate, ogni mille parole. Nel centrosinistra la prima era «sistema», 7,3 ogni mille; nel centrodestra «Trentino», 7,7.

Guardammo anche le parole che mancavano. Nel programma del centrosinistra non comparivano «infermiere», «inglese», «Euregio»; in quello del centrodestra non comparivano «emarginazione», «Internet», «computer». Un'assenza è un dato come gli altri, e a volte dice di più.

Infine scegliemmo sette temi, e per ciascuno alcune parole che lo rappresentassero: le chiamammo **parole traccianti**. Per le politiche sociali erano «lavoro», «casa», «famiglia», «anziani», «giovani», «volontariato» e «sociale»; per l'ambiente «ambiente», «acqua», «rifiuti», «aria», «territorio», «energia» e «sostenibilità». Gli altri temi erano l'autonomia, la salute e la sanità, l'economia, l'istruzione e la cultura, l'innovazione. Per ogni tema sommammo le volte in cui comparivano le parole relative, ogni mille parole piene. Le politiche sociali pesavano 16,8 nel centrosinistra e 15,1 nel centrodestra; l'economia 8,1 e 11,3.

Sapevamo che la scelta delle parole era nostra, e lo scrivemmo: gli autori «hanno scelto, in modo soggettivo» i termini traccianti, «consapevoli che i risultati a cui sono pervenuti sono opinabili», e che con altre parole sarebbero stati diversi: «di questo si assumono congiuntamente la responsabilità».

## C'era già quasi tutto

Rileggendo l'articolo oggi, ci trovo quasi tutto il metodo di questo libro, che si chiama **analisi del contenuto**: lo studio di un insieme di testi fatto con regole scritte prima di cominciare, che dicono che cosa cercare e come contarlo, in modo che chiunque possa rifare il lavoro e controllarlo.

- **Le parole totali e le parole diverse**, che sono il primo sguardo a un testo (capitolo 3).
- **Le frequenze ogni mille parole**, che permettono di confrontare documenti di lunghezza diversa (capitolo 3).
- **Le parole traccianti scelte per tema**: è quello che oggi si chiama dizionario delle categorie, e che in questo libro si costruisce per intero (capitolo 4).
- **La scelta dichiarata come soggettiva**: chi conta sceglie, e deve dirlo.

Mancavano due cose, e non per distrazione: in un fine settimana, per un giornale, non c'era il tempo per farle.

- **La lettura nel contesto.** Contammo «casa» senza guardare le frasi in cui compariva. Ma «casa» può essere l'abitazione, e può essere la casa di riposo, che nel programma del centrodestra compare una volta. Solo leggendo le frasi si sa che cosa si sta contando (capitolo 5).
- **L'elenco delle forme contate.** Scrivemmo «Ospedale/i» e «Lingua/e», con il plurale; ma per «famiglia» e per «sociale» non dicemmo se avevamo contato anche «famiglie» e «sociali». È la mancanza che pesa di più, come si vede fra poco.

Le scelte, invece, erano nostre, come devono essere: chi analizza un testo lo fa per una domanda sua, e decide che cosa contare. Questo non è un difetto da correggere. Basta che le scelte siano scritte, perché chi legge sappia su quali è d'accordo e su quali no.

Anche gli strumenti erano diversi. I programmi di Graziano riconoscevano i sostantivi, gli aggettivi e i verbi, e classificavano le parole in «fondamentali», «comuni» e «meno diffuse»: è un lavoro che gli strumenti gratuiti usati in questo libro non fanno. Graziano non si era limitato a scrivere i programmi: prima aveva studiato il problema anche sul piano teorico, e le tre classi si rifacevano agli studi del linguista Tullio De Mauro, che ha diviso le parole dell'italiano secondo la frequenza d'uso. Il suo *Vocabolario di base della lingua italiana*, del 1980, separa circa duemila parole fondamentali, che da sole coprono circa il 90 per cento di qualunque testo, da quelle usate via via più di rado.

## Rifare i conti, ventitré anni dopo

I due programmi elettorali li ho conservati, e nel novembre 2026, preparando questo libro, ho rifatto i conti con gli strumenti di oggi. Ero curioso di vedere se tornavano.

**Il totale delle parole torna quasi alla parola.** Per il centrosinistra trovo 59.214 parole contro 59.217, e 6.946 parole diverse contro 6.952; per il centrodestra 31.872 contro 31.882, e 5.483 parole diverse, le stesse dell'articolo. Le differenze dipendono da che cosa si conta come parola, per esempio dall'apostrofo: è il tema del capitolo 2.

**Le parole più usate tornano esatte,** a una condizione: dividere per le parole piene, come facevamo allora, e non per tutte le parole. «Sistema» compare 220 volte; diviso per le 30.042 parole piene del programma fa 7,3 ogni mille, come nell'articolo. «Lavoro» (177 volte) fa 5,9, «servizi» (153) 5,1. Diviso per tutte le parole, «sistema» farebbe 3,7. Il capitolo 3 parte proprio da questa differenza.

**Tornano anche le assenze.** Nessuna delle sei parole che l'articolo dava per mancanti compare nel programma in cui l'articolo diceva che mancava.

**I temi, invece, non si possono rifare.** Solo l'economia torna esatta, in tutti e due i programmi. Per gli altri temi ho fatto due conti: con le sole parole scritte nell'articolo, e con i loro plurali e gli aggettivi vicini («sociali», «famiglie», «ambientali», «culturali»). Nel programma del centrosinistra, ogni mille parole piene:

| Tema | Articolo del 2003 | Solo le parole elencate | Con plurali e aggettivi |
|---|---:|---:|---:|
| Politiche sociali | 16,8 | 12,2 | 17,2 |
| Ambiente | 9,5 | 8,2 | 11,3 |
| Istruzione e cultura | 8,4 | 7,3 | 11,9 |
| Autonomia | 15,0 | 16,7 | 19,4 |
| Salute e sanità | 1,9 | 1,8 | 1,8 |
| Economia | 8,1 | 8,1 | 8,1 |

I numeri del 2003 cadono quasi sempre fra le due colonne: contammo alcune forme e non altre. Quali, l'articolo non lo dice. Per l'autonomia il numero dell'articolo è addirittura più basso del conto con le sole parole elencate: forse contammo «Provincia» solo quando era l'istituzione, o lasciammo fuori qualche uso di «Trentino». Si può solo indovinare.

La differenza fra le forme non è un dettaglio. Nel programma del centrosinistra «famiglia» compare 17 volte e «famiglie» 27; «sociale» 74 volte e «sociali» 109. Contando i plurali, o non contandoli, le politiche sociali del centrosinistra passano da 12,2 a 17,2 ogni mille parole.

## La regola che ne viene

Il conteggio del 2003 non era sbagliato. Era un gioco fatto bene, e l'articolo lo chiudeva così: «Il gioco si ferma qui, proseguendo oltre potrebbe proprio perdere le sue caratteristiche prettamente ludiche e forse diventare troppo importante». Per un articolo di giornale bastava nominare le parole traccianti.

Per un metodo che altri possano rifare non basta. Da quell'articolo viene la regola principale di questo libro: **un conteggio si può rifare solo se si conserva e si dichiara tutto quello che serve per rifarlo**. Il dizionario si conserva intero, con ogni forma scritta per esteso, singolari e plurali, maschili e femminili. Si registra che cosa si è tolto dal testo prima di contare, e con quale strumento lo si è estratto. Si scrivono le letture fatte nel contesto, con la ragione di ogni decisione. Serve prima di tutto a chi ha fatto il lavoro, per ricordarsi, a distanza di tempo, come ha proceduto. E serve a chiunque voglia rifarlo: deve trovare gli stessi numeri, oppure sapere esattamente perché non li trova.

## Ricerca da cittadini

Due amici, un fine settimana, programmi fatti in casa, un articolo per gli elettori. Allora non sapevamo di farlo, ma era un esempio di quello che questa collana chiama ***citizen sociology***, la sociologia fatta dai cittadini.

Il nome viene da un'idea nota nelle scienze della natura, la *citizen science*: i cittadini partecipano alla ricerca, per esempio contando gli uccelli di un bosco o misurando la pioggia nel proprio giardino, e mandano i dati ai ricercatori, che li usano nei loro studi. Negli ultimi anni si parla anche di *citizen social science*, la stessa partecipazione applicata alle scienze sociali. In tutte e due, però, il progetto resta dei ricercatori: i cittadini raccolgono i dati, gli studiosi fanno le domande e le analisi.

Nella *citizen sociology*, come la intendo in questa collana, il cittadino fa da sé tutto il percorso: sceglie la domanda, trova i documenti, decide che cosa contare, conta, controlla, e dice che cosa ha trovato. Lo fa con i documenti che le istituzioni già pubblicano e con strumenti gratuiti. Non ha revisori che controllino il suo lavoro prima che esca, e per questo la sua garanzia è un'altra: chiunque deve poter rifare i conti. La regola del paragrafo precedente nasce da qui.

## A chi serve

A chi legge documenti pubblici e vuole poterne dire qualcosa con i numeri, senza fermarsi all'impressione. A chi siede in un consiglio comunale e riceve un piano di cinquecento pagine. A chi lavora in un ufficio di programmazione e vuole sapere come cambia, da un'edizione all'altra, il documento che scrive. A chi fa parte di un sindacato, di un'associazione, di un comitato, e vuole sapere quanto spazio un documento dia ai temi che gli stanno a cuore. A chi scrive sui giornali, e vuole un numero che si possa difendere. A chi studia, e cerca un primo percorso pratico nell'analisi del contenuto.

Non serve saper programmare. Ogni passo si può fare con programmi già pronti, che si usano con il mouse e la tastiera: un browser, un programma di scrittura, un foglio elettronico, Voyant Tools. Per chi programma, ogni capitolo con dei conti ha anche un programma in Python, raccolto nei materiali; ma il libro si legge e si può rifare senza.

## Gli strumenti

Sono tutti gratuiti, e funzionano su Windows, sul Mac e su Linux.

| Che cosa si fa | Con quale strumento | Capitolo |
|---|---|---|
| Estrarre il testo da un PDF | Firefox, che apre i PDF, e LibreOffice Writer | 2 |
| Contare le parole, cercarle, leggerle nelle frasi | Voyant Tools, dal browser o installato sul proprio computer | 2-7 |
| Fare i conti, ordinare, confrontare | il foglio elettronico LibreOffice Calc | 3-7 |
| Rifare tutto con un programma | Python, per chi lo usa | tutti |

Voyant Tools, lo strumento principale, è presentato nel capitolo 2.

## L'esempio del libro

Il metodo vale per qualunque documento scritto: un programma elettorale, un piano urbanistico, il bilancio sociale di una cooperativa, i discorsi di un sindaco in anni diversi. Per provare gli strumenti serve però un esempio da seguire dall'inizio alla fine, e il libro ne usa uno solo: i tre Piani nazionali della prevenzione, 2014-2018, 2020-2025 e 2026-2031.

La domanda dell'esempio è vicina al mio lavoro di un tempo, nella programmazione sanitaria. La salute dipende prima di tutto dalle condizioni in cui le persone vivono: la casa, il reddito, l'istruzione, l'ambiente. Sono quelli che la Carta di Ottawa per la promozione della salute, nel 1986, ha chiamato i prerequisiti della salute. Ma quando un piano arriva alle azioni, spesso chiede soprattutto alle persone di cambiare i loro comportamenti: smettere di fumare, mangiare meglio, muoversi di più. Quanto spazio danno i tre piani alle condizioni, e quanto ai comportamenti? Il capitolo 4 trasforma la domanda in un dizionario, il capitolo 6 dà i numeri.

La sanità, qui, è soltanto l'esempio. Chi legge può mettere al posto dei piani della prevenzione i documenti che gli interessano, e al posto della mia domanda la propria.

La domanda dell'esempio ha una forma che si ritrova in molti altri casi: in un documento, quanto spazio ha un tema rispetto a un altro, e come cambia da un'edizione all'altra. In un piano urbanistico ci si può chiedere quanto si parla di trasporto pubblico e quanto di automobili e parcheggi. Nel bilancio sociale di una cooperativa, quanto spazio hanno i soci lavoratori e quanto i clienti. Nei discorsi di un sindaco, quante volte compaiono i giovani e quante gli anziani, e se il rapporto cambia da un anno all'altro. Ognuna di queste domande si lavora come quella dei piani della prevenzione: si decidono i temi da mettere a confronto, si scrivono le parole che li rappresentano (capitolo 4), le si leggono nelle frasi (capitolo 5), le si contano (capitolo 6). I capitoli seguono i piani della prevenzione, ma ogni passo vale allo stesso modo per un'altra domanda e per altri documenti.

## Che cosa c'è nei prossimi capitoli

- **2. Dal documento al testo.** Dove si trovano i documenti, come si estrae il testo da un PDF, che cosa si toglie e che cosa si tiene, e che cosa vuol dire «parola». Qui si presenta Voyant Tools.
- **3. Le parole più usate.** Quante parole, quali tornano più spesso, le parole vuote, il conteggio ogni mille parole. Per confrontare si divide, e conta per che cosa.
- **4. Il dizionario delle categorie.** Dalla domanda alle definizioni, dalle definizioni alle parole: decidere che cosa si conta prima di contare, e scriverlo forma per forma.
- **5. Leggere nel contesto.** Le concordanze, la lettura per gruppi, le regole che ne vengono.
- **6. Contare e confrontare.** Il dizionario intero in Voyant e nel foglio elettronico, i tre piani a confronto, e come cambia la risposta quando cambia il modo in cui è costruito il numero.
- **7. Dire poco.** Le formule e le parole di moda dei documenti pubblici, che si contano anch'esse; e quello che il conteggio non può vedere.
- **8. Adesso tocca a chi legge.** Tutto il percorso in una pagina, i limiti da dichiarare sempre, e come rifare il lavoro su altri documenti: il piano della prevenzione della propria regione, il programma elettorale del proprio comune, i verbali di un consiglio, i propri scritti.

## Fonti

- G. Manfrini e G. Martini, «Programmi in parole. Un'analisi lessicale», *l'Adige*, 26 ottobre 2003, p. 1 e p. 54 («Centro-destra e centro-sinistra quali parole nei loro programmi»).
- I programmi elettorali delle coalizioni di Lorenzo Dellai e di Carlo Andreotti per le elezioni provinciali trentine del 26 ottobre 2003, nella copia conservata da chi scrive.

# 2. Dal documento al testo

*Dove si trovano i documenti, come si estrae il testo da un PDF, che cosa si toglie e che cosa si tiene, e che cosa vuol dire «parola»*

Un programma che conta le parole non legge un PDF come lo leggerebbe una persona. Il PDF è fatto per essere stampato e guardato: contiene caratteri e la posizione di ciascuno sulla pagina, ma non sa che quei caratteri, uno accanto all'altro, formano parole e frasi. Prima di contare, il testo va estratto dal PDF e messo in un file che contenga soltanto parole, una dopo l'altra.

Sembra un passaggio tecnico, e invece è il primo punto in cui si decide il risultato: che cosa si toglie, con quale strumento si estrae il testo, che cosa si conta come parola. Ognuna di queste scelte sposta i numeri, di poco; ma chi rifà il lavoro con scelte diverse non trova gli stessi numeri, e non sa perché. Questo capitolo serve a fare quelle scelte una volta, e a scriverle.

## Quali documenti

Il metodo di questo libro vale per qualunque documento scritto: il programma di una lista alle elezioni comunali, il piano urbanistico del proprio Comune, la relazione annuale di un ente, il bilancio sociale di una cooperativa, le leggi su un tema in anni diversi. Funziona meglio quando i documenti sono più d'uno e dello stesso genere, perché contare serve soprattutto a confrontare: un documento con un altro, un'edizione con la successiva.

Per provare gli strumenti serve un esempio da seguire dall'inizio alla fine, e il libro ne usa uno solo: i tre Piani nazionali della prevenzione, 2014-2018, 2020-2025 e 2026-2031. Il Piano nazionale è il documento con cui il Ministero della Salute e le Regioni, con un'intesa in Conferenza Stato-Regioni, fissano gli obiettivi della prevenzione per alcuni anni. Li ho scelti perché sono pubblici, perché sono tre edizioni dello stesso documento, quindi confrontabili, e perché è un campo che conosco per averci lavorato. Ma sono l'esempio, non l'argomento. Stanno sul sito del Ministero della Salute (gli indirizzi sono nelle Fonti, in fondo al capitolo): 88, 216 e 249 pagine.

I documenti pubblici si spostano, anche quando sono atti ufficiali: mentre lavoravo a questo libro, uno dei tre piani per qualche giorno non era più all'indirizzo del Ministero. Ne vengono tre regole. Si conserva la copia del file che si è usato, perché fra un anno potrebbe non esserci più, o esserci in una versione diversa. Si annota, in un file di testo accanto ai documenti, dove e quando lo si è preso. E se si è dovuto usare una copia trovata su un altro sito, appena possibile la si confronta con quella ufficiale.

Non esiste un elenco unico dei documenti pubblici. Stanno sui siti degli enti che li producono (Comuni, Regioni, ministeri, aziende pubbliche), nell'albo online dei Comuni, nei bollettini ufficiali delle Regioni e nella Gazzetta Ufficiale; quelli di partiti, associazioni e imprese sui loro siti, e spesso solo per qualche anno. Trovarli è già un pezzo del lavoro.

## Che cosa c'è dentro un PDF

Un PDF può essere di due tipi, e conviene capire subito quale si ha davanti.

Il primo tipo contiene il testo come caratteri: è il PDF prodotto da un programma di scrittura, e sono così quasi tutti i documenti pubblici recenti. Il secondo contiene soltanto le immagini delle pagine: è il PDF fatto con uno scanner, e capita con i documenti vecchi. Per distinguerli basta aprire il file e provare a selezionare una parola con il mouse. Se la parola si evidenzia, il testo c'è. Se si evidenzia l'intera pagina come un'immagine, o non si evidenzia niente, il testo non c'è, e va ricavato con un riconoscimento dei caratteri (OCR, *optical character recognition*), che è un lavoro a parte e non entra in questo libro. I tre Piani nazionali sono tutti del primo tipo.

## Dal PDF al testo, senza programmare

Ogni passo di questo libro si può fare in due modi. Il primo è **senza programmare**: si usano programmi già pronti, che si comandano con il mouse e la tastiera, come un browser, un programma di scrittura, un foglio elettronico. Il secondo è usare un programma in Python, un linguaggio di programmazione: si danno al computer istruzioni scritte, e lui ripete tutti i passi da solo. Il testo dei capitoli segue sempre la prima strada; la seconda è riassunta in fondo a ogni capitolo, nel paragrafo «Per chi usa Python». Le due strade portano agli stessi numeri: l'ho controllato capitolo per capitolo.

Il risultato da ottenere è un file di **solo testo**, con l'estensione `.txt`: un file che contiene le lettere e gli a capo, e nient'altro (né caratteri tipografici, né grassetti, né impaginazione). Bastano due programmi gratuiti, disponibili per Windows, Mac e Linux: il browser Firefox, che apre i PDF da sé, e LibreOffice Writer, il programma di scrittura di LibreOffice.

1. Si apre il PDF con Firefox: clic con il tasto destro sul file, poi Apri con → Firefox.
2. Si fa clic una volta su una pagina, si seleziona tutto il testo (il testo di tutte le pagine diventa azzurro) e lo si copia. Con un documento di duecento pagine ci vuole qualche secondo.
3. In Writer si crea un documento nuovo e si incolla con Modifica → Incolla speciale → **Incolla testo non formattato**. Così Writer prende solo le lettere, senza i caratteri e l'impaginazione del PDF.
4. Si tolgono le parti che non sono testo del documento, come si dice nel prossimo paragrafo.
5. Si salva con File → Salva con nome, scegliendo come tipo di file **Testo (.txt)**. Writer chiede se mantenere il formato, e si risponde **Usa il formato Testo**; poi chiede il set di caratteri, e si sceglie **Unicode (UTF-8)**. Il set di caratteri, o codifica, è il modo in cui le lettere sono scritte nel file; UTF-8 è quello che tutti i programmi di oggi leggono, lettere accentate comprese. Conviene guardare in quale cartella si salva: Writer propone la sua, che di solito non è quella del lavoro.

Il programma con cui si apre il PDF conta. Nelle mie prove il lettore di PDF del browser Chrome non ha copiato niente, e Acrobat Reader ha attaccato l'ultima parola di ogni riga alla prima della riga dopo («dellasalute», «dimotivi»). Firefox ha dato lo stesso testo su cui il libro conta.

Anche fra due strumenti che funzionano bene il testo non è mai identico, perché ciascuno ricostruisce a modo suo le righe e le parole dalla posizione dei caratteri. Nei tre piani le differenze fra il testo copiato a mano e quello estratto da un programma sono meno dell'uno per cento delle parole; nelle categorie contate nel capitolo 6 si riducono a una o due **occorrenze** per piano, cioè a una o due volte in cui una parola compare. Nessuna conclusione cambia, ma per questo lo strumento con cui si è estratto il testo si dichiara.

## Che cosa si toglie

Un documento contiene parti che non sono il suo testo: servono a impaginarlo, a presentarlo, a orientarsi. Contarle vuol dire contare due volte certe parole, o contare parole che il documento non dice. La regola che ho seguito è una sola: **si toglie ciò che il documento ripete per impaginarsi**. In quasi tutti i documenti lunghi si tratta di tre cose.

**Il frontespizio.** Le poche righe in cima alla prima pagina: il nome dell'ente, il titolo, la data.

**L'indice.** È la parte che pesa di più, e la ragione per toglierlo è precisa: l'indice ripete i titoli dei capitoli e dei paragrafi, e quindi conta due volte proprio le parole dei titoli, cioè quelle dei temi principali. Un documento può averne più d'uno: nell'esempio del libro, il piano 2026-2031 ne ha due, perché un allegato ha un indice suo.

Togliere l'indice richiede un po' di attenzione, perché dentro l'indice c'è anche la riga del primo capitolo, che è quella dove si vuole arrivare. Le due righe si distinguono così: nell'indice il titolo è seguito da una fila di puntini e dal numero di pagina; nel testo vero il titolo è da solo, e dopo comincia il primo paragrafo.

**Le testatine.** Molti documenti ripetono in cima o in fondo a ogni pagina il titolo del documento o del capitolo, e una volta estratte queste righe finiscono nel testo una volta per pagina. Per controllare si cerca in Writer, con Modifica → Trova e sostituisci, una frase che si vede in cima alle pagine del PDF, e si preme **Trova tutto**: Writer dice quante volte l'ha trovata. Se sono all'incirca tante quante le pagine, è una testatina, e la si toglie: si lascia vuota la casella Sostituisci con e si preme **Sostituisci tutto**. Nei tre Piani della prevenzione non ce ne sono; nel capitolo 7 se ne vedrà un esempio. I numeri di pagina invece si possono lasciare: le cifre, come si vedrà alla fine del capitolo, non sono parole.

Gli indirizzi web («www.salute.gov.it/…») non sono testo del documento, e Voyant li spezza in parole («www», «salute», «gov», «it»). Nei tre piani pesano meno dell'uno per cento, e nessuna di quelle parole pesa sui conti del libro: la sola che il libro conta, «salute» di www.salute.gov.it, vale una, tre e due volte su centinaia. Li ho lasciati, e lo dichiaro. In un documento pieno di indirizzi, come una bibliografia, conviene toglierli.

## Che cosa si tiene

Più delicato è riconoscere ciò che si ripete e va tenuto. Molti documenti seguono un modello: una relazione annuale con le stesse voci per ogni servizio, un piano con la stessa scheda per ogni progetto. Nell'esempio del libro, nei piani 2020-2025 e 2026-2031 ogni programma ha una scheda con le stesse voci fisse: «Intersettorialità», «Comunicazione», «Formazione», «Equità», che tornano decine di volte. Sembrano intestazioni da togliere, ma sono il modello del documento, che obbliga ogni parte a dire qualcosa su quei temi: il conteggio lo deve vedere. Il capitolo 6 ci tornerà, perché spiega una parte della crescita della parola «equità» dal 2020 in poi. Restano anche le tabelle, che sono testo del documento anche se, estratte, perdono la loro forma.

La regola completa, quindi, è: si toglie ciò che il documento ripete per impaginarsi, si tiene ciò che ripete perché il suo modello lo chiede. Quando il caso è dubbio, si tiene, e lo si annota.

Le scelte si scrivono. Nei materiali del capitolo c'è un piccolo file, una riga per ogni taglio, con il punto in cui comincia e quello in cui finisce:

| Piano | Il taglio comincia con | e finisce prima di | Che cosa si toglie |
|---|---|---|---|
| 2014-2018 | Indice | 1. Introduzione | l'indice del piano |
| 2020-2025 | Indice | Sintesi | l'indice del piano |
| 2026-2031 | Sommario | 1. Introduzione | l'indice del piano |
| 2026-2031 | Sommario | Finalità e criteri ispiratori | l'indice dell'allegato sull'equità |

Più il frontespizio, che sta prima dell'indice. Con questa tabella chiunque rifà gli stessi tagli sullo stesso PDF, e ottiene lo stesso testo.

## Che cosa vuol dire «parola»

L'ultima scelta sembra la più ovvia, e non lo è. Il caso più comune è l'apostrofo: «dell'aria» è una parola o sono due? Con le impostazioni di partenza Voyant, lo strumento che si userà da qui in avanti, la tiene come una parola sola. Cercando «aria» nei tre piani, la trova 10 volte; dividendo all'apostrofo le volte sono 77, perché 67 stanno dentro «dell'aria», «all'aria» e simili.

Per questo libro una parola è **una sequenza di lettere**: l'apostrofo, il trattino, le cifre e ogni altro segno la interrompono. Così «aria» si trova sempre, comunque sia scritta la parola che la precede. Il prezzo è che compaiono parole come «dell» e «all», che non sono parole vere; ma sono parole vuote (preposizioni e articoli), che il capitolo 3 insegna a mettere da parte. Lo stesso vale per il trattino: «socio-economica» diventa «socio» ed «economica», e il dizionario delle categorie (capitolo 4) scriverà le espressioni con il trattino per intero, perché le si trovi.

**Voyant Tools** è un ambiente per leggere e analizzare testi, nato in Canada dal lavoro di due studiosi di informatica umanistica, Stéfan Sinclair e Geoffrey Rockwell, e tradotto in italiano da un gruppo dell'AIUCD, l'Associazione per l'Informatica Umanistica e la Cultura Digitale. È gratuito e si usa dal browser, all'indirizzo voyant-tools.org, senza installare niente e senza registrarsi. Si caricano i testi, e Voyant li mostra in una serie di riquadri: le parole più frequenti, il loro andamento lungo il documento, le righe in cui compaiono. Due avvertenze: i testi caricati finiscono sul server di Voyant, il che per documenti pubblici non è un problema, per testi riservati sì; e il sito a volte non risponde, per qualche ora o qualche giorno, per manutenzione o per un guasto, e in quei momenti Voyant non si può usare. Per tutte e due c'è un rimedio: Voyant si può installare gratis sul proprio computer, con il nome di **Voyant Server**, e allora funziona senza rete, i testi non escono dal computer e il sito fermo non conta più, perché Voyant gira sul proprio computer. I passi per installarlo sono nel LEGGIMI della cartella `capitolo-2` dei materiali (si veda la pagina «I materiali», all'inizio del libro). Per il sito o per Voyant Server, le istruzioni del libro sono le stesse.

In Voyant la scelta della parola come sequenza di lettere si chiama **Limiti di parola semplici** (nell'interfaccia inglese *Simple Word Boundaries*) e va impostata prima di caricare i testi:

1. sulla pagina iniziale di Voyant (voyant-tools.org/?lang=it) si aprono le opzioni con la piccola icona a forma di interruttore (un cursore azzurro), in alto a destra nella barra del riquadro **Aggiungi Testi**, fra l'icona della lingua e il punto interrogativo;
2. nelle opzioni si sceglie Processing → Tokenizzazione → **Limiti di parola semplici**;
3. si caricano i file con il pulsante **Carica**, sotto il riquadro bianco, selezionandoli tutti insieme. I testi non vanno incollati nel riquadro bianco: tutto ciò che vi si incolla diventa un documento solo, e non si potrebbe più contare documento per documento.

Con questa impostazione i conteggi di Voyant e quelli di un programma in Python che divide alla stessa maniera sono identici, parola per parola, in due piani su tre. Nel piano 2014-2018 il programma conta una parola in più: il segno «¼», che Python prende per una lettera e Voyant no.

## Che cosa tenere

- Si conserva la copia di ogni documento usato, e si annota dove e quando lo si è preso.
- Si toglie ciò che il documento ripete per impaginarsi (frontespizio, indice, testatine) e si tiene ciò che ripete perché il suo modello lo chiede. I tagli si scrivono in un file.
- Si dichiara con quale strumento si è estratto il testo: strumenti diversi danno testi un po' diversi.
- Si dichiara che cosa vale come parola. In questo libro, una sequenza di lettere.

Con i testi pronti si può cominciare a contare. Il prossimo capitolo parte dalle parole più usate.

## Per chi usa Python

Nella cartella `capitolo-2` dei materiali c'è un programma che fa gli stessi passi da solo: estrae il testo dai tre PDF con `pdftotext`, toglie le parti elencate nel file dei tagli e gli indirizzi web, e scrive i tre file di testo. `pdftotext` fa parte di Poppler, una raccolta di programmi gratuiti per i PDF; le istruzioni per installarlo sono nel LEGGIMI della cartella, che spiega anche in che cosa il testo di `pdftotext` differisce da quello copiato a mano. Il programma divide le parole come Voyant con i Limiti di parola semplici.

## Fonti

- Ministero della Salute, *Piano nazionale della prevenzione 2014-2018*, intesa Stato-Regioni del 13 novembre 2014, Rep. atti n. 156/CSR: <https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_2285_allegato.pdf> (consultato il 25 novembre 2026).
- Ministero della Salute, *Piano nazionale della prevenzione 2020-2025*, intesa Stato-Regioni del 6 agosto 2020, Rep. atti n. 127/CSR: <https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_2955_allegato.pdf> (consultato il 25 novembre 2026).
- Ministero della Salute, *Piano nazionale della prevenzione 2026-2031*, intesa Stato-Regioni del 21 maggio 2026, Rep. atti n. 69/CSR: <https://www.salute.gov.it/new/sites/default/files/2026-05/piano%20nazionale%20prevenzione.pdf> (consultato il 25 novembre 2026).
- Mozilla, *Firefox*: <https://www.mozilla.org/it/firefox/>
- *LibreOffice*: <https://it.libreoffice.org>
- S. Sinclair e G. Rockwell, *Voyant Tools*: <https://voyant-tools.org>
- *Voyant Server*, Voyant da installare sul proprio computer: <https://github.com/voyanttools/VoyantServer> (versione 2.6.26, consultato il 26 novembre 2026).
- Poppler, raccolta di programmi per i PDF, che comprende `pdftotext`: <https://poppler.freedesktop.org>

# 3. Le parole più usate

*Quante parole, quali tornano più spesso, le parole vuote e il conteggio ogni mille parole: per confrontare si divide, e conta per che cosa*

Nell'articolo del 2003 raccontato nel capitolo 1, la parola più usata nel programma del centrosinistra era «sistema»: 7,3 volte ogni mille parole. Per questo libro ho rifatto il conto sullo stesso programma elettorale, contando le parole come le conta Voyant, e ho trovato un altro numero: «sistema» compare 220 volte su 59.214 parole, cioè 3,7 ogni mille. La metà.

Il testo è lo stesso, e il conteggio non è cambiato: «sistema» compariva 220 volte allora e compare 220 volte oggi. È cambiato il numero per cui si divide. Oggi ho diviso per tutte le parole del programma, 59.214. Nel 2003 Graziano Manfrini e io avevamo diviso per le sole **parole piene**, cioè sostantivi, aggettivi e verbi, che nel programma erano 30.042; e 220 diviso 30.042, per mille, fa proprio 7,3. I due numeri sono giusti tutti e due, ma rispondono a domande diverse. L'articolo diceva per che cosa aveva diviso in una riga, che un lettore poteva facilmente saltare.

È la lezione di questo capitolo, e vale per qualunque documento: per confrontare documenti diversi, le volte di una parola si dividono per un altro numero, il **denominatore**, e il denominatore conta quanto le volte. Il capitolo insegna i primi conti che si fanno su un insieme di testi: quante parole contiene, quali tornano più spesso, come si mettono da parte quelle che non dicono niente e come si confrontano documenti di lunghezza diversa. Alla fine c'è una prima lettura dei tre Piani nazionali della prevenzione, l'esempio del libro.

## Quante parole, quante parole diverse

Il primo sguardo a un insieme di testi è il più semplice: quanto è lungo ciascuno, e quante parole diverse usa. In Voyant, caricati i testi come si è visto nel capitolo 2, lo dice il riquadro **Sommario**, in basso a sinistra: «Questo corpus contiene 3 documenti con 238,606 totale parole e con 11,057 forme di parola uniche». Corpus è il nome che si dà all'insieme dei testi su cui si lavora. I numeri sono scritti all'inglese, con la virgola per le migliaia: 238.606 parole, 11.057 parole diverse.

Le parole di ogni documento si leggono nella linguetta **Documenti**, accanto al Sommario. Nei tre piani:

| Piano | Parole | Parole diverse |
|---|---:|---:|
| 2014-2018 | 45.600 | 5.897 |
| 2020-2025 | 107.796 | 7.386 |
| 2026-2031 | 85.210 | 6.467 |

Le parole diverse, che Voyant chiama «forme di parola uniche», vanno intese alla lettera: sono le forme, non le parole del vocabolario. «Piano» e «piani» sono due forme, «promuovere» e «promuove» altre due. Un vocabolario della lingua le raccoglie sotto una voce sola: «piano» per il singolare e il plurale, «promuovere» per tutte le forme del verbo. Quella voce, la forma che si cerca nel vocabolario, si chiama **lemma**. Alcuni programmi sanno ricondurre ogni forma al suo lemma, e allora contano «piano» e «piani» come una parola sola. Voyant non lo fa: per lui «piano» e «piani» sono due parole diverse, contate ciascuna per conto suo, e «promuovere», «promuove» e «promuovono» sono tre. Per questo le parole diverse del Sommario sono molte più delle voci che un vocabolario elencherebbe per gli stessi testi.

Il libro fa come Voyant, e conta le forme così come sono scritte: ogni numero si può ricontrollare cercando nel testo proprio quella parola. Quando servirà contare insieme singolare e plurale, il dizionario del capitolo 4 scriverà le forme una per una: «ambiente» e «ambienti», «reddito» e «redditi».

Il Sommario dà anche un numero che conviene conoscere per non farsi ingannare: la **densità del vocabolario**, cioè le parole diverse divise per le parole totali. Il piano 2014-2018 ha 0,129, il piano 2020-2025 0,069. Sembra che il primo abbia un lessico quasi doppio. Non è così: più un testo è lungo, più le parole già usate tornano, e la densità scende da sola. Il piano 2014-2018 è lungo meno della metà dell'altro, e per questo ha una densità più alta. La densità si confronta solo fra testi di lunghezza simile.

## Le parole più frequenti, e quelle vuote

Le parole più frequenti di un testo italiano sono sempre le stesse, qualunque sia l'argomento. Nei tre piani, contando tutto, le prime dieci sono «di», «e», «la», «in», «per», «il», «del», «della», «a», «l»: da sole fanno più di una parola su cinque. Lo stesso vale per un programma elettorale, un romanzo o un verbale di condominio. Sono le **parole vuote**: articoli, preposizioni, congiunzioni, pronomi, le forme più comuni di «essere» e «avere». Servono a tenere insieme la frase, ma non dicono di che cosa parla il testo.

Per vedere le parole che lo dicono, le parole vuote si mettono da parte. Lo si fa con una **lista di parole vuote**: un elenco, una parola per riga, di ciò che il conteggio deve saltare. Voyant ne ha una per l'italiano, di 279 parole, e la applica da solo quando riconosce la lingua dei testi. Nel riquadro **Termini**, in alto a sinistra (si passa dalla nuvola di parole alla tabella con la linguetta «Termini»), le parole compaiono già senza le vuote, in ordine di frequenza, con il numero di volte nella colonna Conteggio.

La lista di Voyant contiene anche «dell», «all», «nell», cioè i pezzi che restano dividendo le parole all'apostrofo, come fa questo libro: è pensata per la stessa scelta fatta nel capitolo 2.

Ma una lista di parole vuote è una scelta, e come le altre scelte del libro va guardata e dichiarata. Due cose possono andare storte.

La prima: la lista può togliere parole che servono. Contiene «non», «più», «tutti», che in un primo sguardo si mettono da parte; ma chi studia, per esempio, quanto un documento generalizza («tutti i cittadini», «in tutti i settori») o che cosa esclude vuole vederle.

La seconda: la lista può lasciare parole che in quel genere di documenti sono vuote, anche se nella lingua non lo sono. Nei piani della prevenzione «piano», «nazionale», «regionale», «obiettivi» tornano in ogni pagina, perché sono il modo in cui un piano parla di sé. Chi vuole vedere oltre può aggiungerle alla lista. In Voyant si fa così:

1. nel riquadro in alto a sinistra si sceglie la linguetta **Cirrus**, la nuvola di parole: dalla linguetta Termini la modifica non riesce;
2. si porta il mouse sulla barra in cima al riquadro e si fa clic sull'icona a forma di interruttore, accanto al punto interrogativo. Si apre la finestra **Opzioni**;
3. accanto a «Lista di parole non significative», il nome che Voyant dà in italiano alla lista di parole vuote, si preme **Modifica la lista**. Si apre la lista italiana, una parola per riga;
4. in fondo alla lista si aggiungono le parole nuove, una per riga, e si conferma;
5. si lascia spuntata la casella **applica globalmente**, perché la lista valga per tutti i riquadri, e si preme **Conferma**.

Nella stessa finestra c'è una voce che si confonde facilmente con questa: **White List**, con il suo pulsante *Edit List*. Fa il contrario: tiene soltanto le parole elencate. Chi ci scrive «nazionale» e «regionale» si trova una nuvola con quelle due parole e nient'altro. Se capita, il pulsante **Reset**, in basso a sinistra, rimette le opzioni come all'inizio.

Nei tre piani, aggiunte «nazionale» e «regionale» alla lista, la tabella dei Termini perde la dodicesima e la sedicesima parola, e salgono «vita», «sistema» e «promozione».

La regola che ho seguito: per leggere le parole più frequenti si usa la lista di Voyant così com'è, e la si dichiara; se la si modifica, si registra la lista modificata, con le parole aggiunte e tolte. Per i conteggi, invece, la lista non serve, per la ragione che si vedrà più avanti, nella sezione «Che cosa sta al denominatore».

## Ogni mille parole

Il piano 2014-2018 nomina la salute 279 volte, il piano 2020-2025 1.029 volte. Vuol dire che il secondo parla di salute quasi quattro volte di più? No: è anche più del doppio più lungo. Per confrontare documenti di lunghezza diversa, le volte si dividono per le parole del documento.

Il risultato è una frazione piccola: 279 diviso 45.600 fa 0,0061. Per leggerla meglio la si moltiplica per mille, e si ottiene 6,1 **ogni mille parole**: in un piano lungo mille parole, la salute comparirebbe sei volte. Allo stesso modo il piano 2020-2025 dà 9,5 ogni mille, il piano 2026-2031 8,6.

Ora i piani si possono confrontare, perché i loro numeri sono riportati alla stessa lunghezza, mille parole. Contando le volte, il piano 2020-2025 nomina la salute quasi quattro volte più del piano 2014-2018 (1.029 contro 279); ma è anche più di due volte più lungo (107.796 parole contro 45.600). Ogni mille parole, la differenza si riduce a 9,5 contro 6,1: il secondo piano nomina la salute circa una volta e mezza più spesso del primo, non quattro volte. Il resto della differenza veniva soltanto dalla lunghezza.

Il conto si fa nel foglio elettronico, ed è il modo più sicuro, perché si vede che cosa si divide per che cosa. In una colonna le volte, in quella accanto le parole del documento, nella terza la formula:

```
=B2/C2*1000
```

dove B2 è la cella con le volte e C2 quella con le parole del documento.

Voyant fa lo stesso conto da sé, in due posti, e tutti e due vanno letti con attenzione. Il grafico **Andamenti**, in alto a destra, mostra la frequenza di una parola in ogni documento come frazione: per la salute nel piano 2020-2025 si legge circa 0,0095, che spostando la virgola di tre posti diventa 9,5 ogni mille. Lo strumento **Parole del Documento**, nella linguetta accanto agli Andamenti, ha una colonna Relativa che dà invece le volte ogni milione di parole, con le migliaia scritte all'inglese: «9,546» vuol dire 9.546 per milione, cioè 9,5 ogni mille. Qui c'è una trappola. Un lettore italiano legge «9,546» come nove virgola cinque, e il numero gli sembra giusto, perché 9.546 per milione fa proprio 9,5 ogni mille. Ma la coincidenza tiene solo per le parole frequenti, quelle che compaiono almeno mille volte per milione. Una parola più rara, che compare poco meno di una volta ogni mille parole, nella stessa colonna è scritta «962», senza virgola, e a prima vista sembra cento volte più frequente della salute. Nella stessa colonna, quindi, le cifre vanno lette in due modi diversi, e chi le ricopia nel foglio elettronico senza pensarci sbaglia di mille volte. Prima di usare un numero di Voyant conviene sempre chiedersi in che unità è scritto: una frazione, le volte per milione, le volte ogni mille. La trappola si ritroverà nel capitolo 7.

Ogni mille parole è la misura che il libro userà da qui in avanti.

## Che cosa sta al denominatore

Si torni alla parola «sistema» nel programma del 2003. Lo stesso conteggio, 220 volte, dà tre frequenze diverse, a seconda di che cosa si mette al denominatore:

| Diviso per | Parole | Ogni mille |
|---|---:|---:|
| tutte le parole | 59.214 | 3,7 |
| tutte le parole tranne quelle della lista di Voyant | 33.886 | 6,5 |
| le sole parole piene (sostantivi, aggettivi, verbi), come nel 2003 | 30.042 | 7,3 |

Nessuno dei tre numeri è sbagliato. Ognuno risponde a una domanda un po' diversa: quanto pesa la parola su tutto il testo, o soltanto sulle parole che portano significato. Sbagliato è dare il numero senza dire di quale dei tre si tratta, perché chi rifà il conto ne trova un altro e non sa perché.

Il terzo denominatore, le parole piene, richiede di riconoscere per ogni parola se è un sostantivo, un aggettivo o un verbo: un'analisi grammaticale che nel 2003 Graziano Manfrini aveva fatto con i suoi programmi, e che Voyant non fa. Il secondo dipende dalla lista di parole vuote: chi ne usa un'altra trova un altro numero. Per questo, nei conteggi, ho scelto il primo: tutte le parole del documento, comprese le parole vuote. È il numero che Voyant dà nel Sommario e nella linguetta Documenti (45.600 parole per il piano 2014-2018), lo stesso che si è usato per la salute nella sezione «Ogni mille parole». È il numero che qualunque strumento dà, e che non dipende da nessuna lista. La lista delle parole vuote serve per guardare le parole più frequenti, non per dividere.

È anche il denominatore che usano gli Andamenti e la colonna Relativa di Voyant: i suoi numeri e quelli del foglio elettronico tornano.

## Una prima lettura

Con questi strumenti si può dare un primo sguardo ai tre piani. Le parole più frequenti di ciascuno, senza le parole vuote della lista di Voyant, con le volte ogni mille parole:

| | 2014-2018 | 2020-2025 | 2026-2031 |
|---|---|---|---|
| 1 | salute 6,1 | salute 9,5 | salute 8,6 |
| 2 | rischio 4,6 | prevenzione 7,0 | prevenzione 7,6 |
| 3 | prevenzione 4,5 | rischio 4,1 | almeno 5,0 |
| 4 | attività 2,7 | interventi 3,8 | obiettivi 4,7 |
| 5 | malattie 2,7 | sorveglianza 3,3 | sorveglianza 3,7 |
| 6 | fattori 2,7 | obiettivi 3,3 | indicatori 3,6 |
| 7 | interventi 2,6 | attività 3,1 | rischio 3,5 |
| 8 | nazionale 2,5 | lavoro 3,1 | azioni 3,4 |
| 9 | popolazione 2,5 | malattie 3,1 | regionale 3,3 |
| 10 | sicurezza 2,3 | vita 2,8 | malattie 3,3 |

La prima cosa che la tabella dice è la più ovvia: salute e prevenzione in cima, in tutti e tre. Le parole più frequenti dicono l'argomento di un documento, quasi mai la sua impostazione. Per sapere se un piano parla più dei prerequisiti della salute o degli stili di vita, la domanda del libro, bisogna decidere prima quali parole contare: è il dizionario del capitolo 4.

La seconda cosa è una parola che non ci si aspetta. Nel piano 2026-2031 la terza parola più usata è «almeno»: 424 volte, contro 94 nel piano precedente e 14 in quello del 2014. Non è nella lista delle parole vuote, e non è un tema. Per capire che cosa ci fa lì bisogna leggere le righe in cui compare, nel riquadro **Contesti**, in basso a destra: scritta una parola nella sua casella di ricerca, Voyant mostra ogni volta che compare, con le parole prima e dopo. Le righe di «almeno» sono quasi tutte nelle tabelle degli indicatori, quelle che fissano i traguardi del piano: «Almeno 1» compare più di duecento volte, «almeno il 50%» quattordici. Accanto a «almeno», fra le prime dieci del 2026-2031, salgono «indicatori» e «obiettivi».

Una parola frequente e inattesa è un segnale: dice dove guardare, non che cosa concludere. Qui indica una parte del documento, le tabelle dei traguardi, che nel piano 2026-2031 pesa molto più che nei precedenti. Che quei traguardi siano molti o pochi, ambiziosi o facili, la frequenza non lo dice: lo dice la lettura. È la stessa cosa vista nel capitolo 2 con le voci fisse delle schede: la forma del documento si vede nei conteggi, e chi conta deve riconoscerla per non scambiarla per il contenuto.

## Che cosa tenere

- Una frequenza è una divisione: si dice sempre per che cosa si è diviso.
- Le parole vuote si mettono da parte per guardare le parole più frequenti; la lista usata si dichiara, e se la si modifica si registra.
- Per confrontare documenti di lunghezza diversa si conta ogni mille parole, dividendo per tutte le parole del documento. In Voyant la colonna Relativa è per milione.
- La densità del vocabolario si confronta solo fra testi di lunghezza simile.
- Le parole più frequenti dicono l'argomento, non l'impostazione; una parola frequente e inattesa dice dove leggere.

Le parole più frequenti le sceglie il testo. Per contare quelle che interessano a chi fa la domanda, bisogna sceglierle prima e scriverle: è il dizionario delle categorie, nel prossimo capitolo.

## Per chi usa Python

Nella cartella `capitolo-3` dei materiali c'è un programma che, per ogni file di testo, conta le parole e le parole diverse, elenca le parole più frequenti senza la lista di parole vuote di Voyant (copiata nella stessa cartella) e calcola le volte ogni mille parole. Divide le parole come Voyant con i Limiti di parola semplici, e dà gli stessi numeri del Sommario e della tabella dei Termini.

## Fonti

- G. Manfrini e G. Martini, «Programmi in parole. Un'analisi lessicale», *l'Adige*, 26 ottobre 2003.
- S. Sinclair e G. Rockwell, *Voyant Tools*: <https://voyant-tools.org>
- La lista di parole vuote italiane di Voyant, `stop.it.txt`, nel codice del programma: <https://github.com/voyanttools/trombone/blob/master/src/main/resources/org/voyanttools/trombone/stopwords/stop.it.txt> (consultata il 26 novembre 2026).
- I tre Piani nazionali della prevenzione: si vedano le Fonti del capitolo 2.

# 4. Il dizionario delle categorie

*Dalle definizioni alle parole: decidere che cosa si conta prima di contare, e scriverlo forma per forma*

Il capitolo 3 si è chiuso con una constatazione: le parole più frequenti dicono l'argomento di un documento, quasi mai la sua impostazione. Nei tre Piani della prevenzione in cima ci sono «salute» e «prevenzione», com'era ovvio. Per rispondere a una domanda vera, per esempio quanto spazio un programma elettorale dia ai giovani, o quanto un piano urbanistico parli di verde e quanto di parcheggi, le parole da contare non si lasciano scegliere al testo: le sceglie chi fa la domanda, e le sceglie prima.

Lo strumento è il **dizionario delle categorie**: un elenco di categorie, ognuna con le parole che la rappresentano. È lo strumento più vecchio dell'analisi del contenuto fatta con il computer. Uno dei primi programmi che lo usavano, il General Inquirer, nacque a Harvard nei primi anni Sessanta, con Philip Stone, e le sue categorie in inglese si trovano ancora dentro Voyant. Le «parole traccianti» del 2003, raccontate nel capitolo 1, erano un piccolo dizionario delle categorie: sette temi, poche parole per tema.

Questo capitolo insegna a scriverne uno. Non usa strumenti: il dizionario è un lavoro di scrittura, che si fa con le definizioni e con un foglio elettronico. È anche il capitolo in cui si decide di più, perché il numero finale dipende da che cosa il dizionario contiene.

## Prima la domanda, poi le definizioni

Un dizionario comincia da una domanda, detta in una frase. Quella dell'esempio del libro viene da un filone di studi sulla politica sanitaria, che in inglese ha un nome: *lifestyle drift*, la deriva verso gli stili di vita. Jennie Popay, Margaret Whitehead e David Hunter, in un editoriale del 2010, la descrivono come la tendenza delle politiche a partire riconoscendo che bisogna agire sulle condizioni sociali ed economiche da cui nascono le disuguaglianze di salute, per poi scivolare verso i fattori dello stile di vita individuale. Un documento riconosce che la salute dipende prima di tutto dalle condizioni in cui le persone vivono, e poi, quando arriva alle azioni, propone soprattutto di cambiare i comportamenti: smettere di fumare, mangiare meglio, muoversi di più. La domanda, per i tre Piani nazionali della prevenzione, è quanto spazio diano alle condizioni e quanto ai comportamenti.

Per le condizioni c'è una definizione autorevole, la Carta di Ottawa per la promozione della salute, del 1986: «Condizioni e risorse fondamentali della salute sono: la pace, la casa, l'istruzione, il cibo, il reddito, un eco-sistema stabile, la continuità delle risorse, la giustizia e l'equità sociale». Sono i **prerequisiti della salute**, e diventano la prima famiglia del dizionario, che chiamo **P**. Ogni prerequisito della Carta è una categoria: P1 la pace, P2 la casa, e così via fino a P8, la giustizia e l'equità. Davanti c'è la seconda famiglia, **S**, gli stili di vita: i quattro della prevenzione classica, cioè fumo, alcol, alimentazione e attività fisica.

Ogni categoria si definisce prima a parole, e solo dopo si scrivono le parole da contare. La definizione è quella che decide i casi difficili. Un esempio: il cibo compare in due famiglie. Come prerequisito (P4) è averne abbastanza e poterselo permettere; come stile di vita (S3) è che cosa si sceglie di mangiare. «Povertà alimentare» va nella prima, «consumo di frutta e verdura» nella seconda, e la definizione dice perché.

Il dizionario non deve presupporre il risultato. Misura quanto spazio occupano le due famiglie, qualunque esso sia: se i piani parlassero più di prerequisiti che di stili di vita, il dizionario lo dovrebbe mostrare allo stesso modo.

## Scritto prima di contare

La prima versione del dizionario l'ho scritta prima di contare qualunque cosa nei piani. La ragione è semplice: chi sceglie le parole guardando i risultati sceglie, anche senza volerlo, quelle che danno il risultato che si aspetta. Scritto prima, il dizionario è una dichiarazione: questo è ciò che intendo per «casa», per «reddito», per «fumo».

Poi il dizionario cambia, ed è giusto che cambi: leggendo i testi si scoprono significati che non si erano previsti. Ma ogni cambiamento ha una ragione scritta, e le versioni si conservano tutte, come si vede alla fine del capitolo.

## Le categorie che si aggiungono, e quelle che restano a zero

L'elenco che si trova nella Carta di Ottawa, quello citato in precedenza, non nomina il lavoro e l'ambiente di vita fra i prerequisiti. La Carta ne parla più avanti, dove chiede di creare ambienti capaci di sostenere la salute: «Il mutare dei modelli di vita, del lavoro e del tempo libero influisce in modo decisivo sulla salute. Lavoro e tempo libero devono divenire fonti di benessere per tutti. Il modo stesso in cui la società organizza il lavoro deve contribuire a renderla più sana». Li ho aggiunti come due categorie della famiglia P, P9, il lavoro (averlo, non averlo, averlo precario) e P10, l'ambiente di vita (l'aria, l'acqua, il rumore, l'inquinamento), e lo dichiaro come una scelta mia. Allo stesso modo ho aggiunto agli stili di vita S5, le dipendenze e il gioco d'azzardo, che nei piani hanno un programma proprio, e S0 e P0, per le parole che nominano la famiglia in generale («stili di vita», «determinanti sociali»).

Una categoria aggiunta cambia il risultato, e il capitolo 6 mostrerà quanto: con l'ambiente i prerequisiti pesano più degli stili di vita in tutti e tre i piani; tenendo soltanto i prerequisiti sociali ed economici, gli stili di vita pesano quasi il doppio, o più. Per questo le aggiunte si dichiarano una per una, e chi legge può toglierle.

Al contrario, una categoria che resterà probabilmente vuota non si toglie. La pace è il primo prerequisito di Ottawa, e nei tre piani «pace» e «guerra» non compaiono mai («guerre» una volta sola, e per un'altra ragione, come si vedrà nel capitolo 6). Lo zero è un risultato: dice che cosa un documento non considera, ed è spesso più interessante di quello che considera.

## Ogni forma per intero

Il capitolo 1 ha mostrato perché i conti del 2003 si rifanno solo in parte: l'articolo nominava le parole traccianti, ma non diceva quali forme aveva contato. «Famiglia» o anche «famiglie»? «Sociale» o anche «sociali»? Ogni risposta dà un numero diverso.

La regola di questo libro è che **ogni forma contata si scrive per intero**: singolare e plurale, maschile e femminile, aggettivi, espressioni di più parole. La categoria P2, la casa, non è la parola «casa», ma un elenco: abitazione, abitazioni, abitativo, abitativa, abitativi, abitative, alloggio, alloggi, edilizia residenziale pubblica, senza dimora, sfratto, affitto, disagio abitativo, emergenza abitativa, e così via.

Esiste una scorciatoia, e conviene conoscerla per non usarla. Voyant accetta l'asterisco: `rifiut*` trova tutte le parole che cominciano con «rifiut». Prende «rifiuti», che sarebbe una parola dell'ambiente, ma anche «rifiuto» e «rifiutare», che nei piani possono voler dire tutt'altro. L'asterisco nasconde le forme che conta, e chi rifà il lavoro non sa quali erano. Le forme scritte una per una sono più lunghe da preparare, ma si leggono, si discutono e si correggono.

Due regole completano la scrittura delle forme.

**Le grafie diverse si scrivono tutte.** «Socio-economico», «socioeconomico» e «socio economico» sono la stessa parola, ma per un programma sono due cose diverse: la parola unita e le due parole separate, perché il trattino vale come uno spazio. Il dizionario le elenca tutte e due.

**Ogni occorrenza va in una categoria sola, e vince l'espressione più lunga.** In «povertà alimentare» c'è la parola «povertà», che da sola appartiene al reddito (P5). Ma l'espressione intera appartiene al cibo (P4), e conta solo lì: «povertà», dentro «povertà alimentare», non si conta una seconda volta. Senza questa regola la stessa frase finirebbe in due categorie, e i totali crescerebbero da soli. Un programma applica la regola da sé. Ma questo libro è scritto prima di tutto per chi non programma: ogni passo si fa con programmi già pronti, e i programmi in Python sono un'aggiunta per chi li sa usare. Chi non programma applica la regola nel foglio elettronico: a ogni forma si tolgono le volte in cui compare dentro un'espressione più lunga, con una sottrazione che resta scritta nella cella e si può ricontrollare. Il capitolo 6 mostra come, passo per passo.

## Le parole sicure, quelle da leggere, le trappole

Non tutte le parole di una categoria sono ugualmente affidabili. Per questo, accanto a ogni forma, il dizionario scrive che cosa farne quando la si trova nei testi: se contarla senz'altro, se guardare prima le frasi in cui compare, o se toglierla dal conto. È la **regola** della forma, e le regole sono tre, secondo quanto ci si può fidare della parola.

- **Si conta**: la parola, in quei documenti, ha un significato solo. «Disoccupazione» è sempre il lavoro che manca; «tabagismo» è sempre il fumo.
- **Da leggere**: la parola ha più significati, e si decide guardando le frasi in cui compare. È il lavoro del capitolo 5.
- **Si esclude**: un'espressione che contiene una parola della categoria, ma parla d'altro. È la **trappola** riconosciuta, e si scrive nel dizionario come le altre forme, perché chi rifà il conto sappia che cosa è stato tolto.

Le trappole sono la parte più istruttiva del dizionario, perché mostrano quanto una parola da sola possa ingannare. Tre esempi dai piani.

**La casa.** «Casa» è da leggere, e alcune sue espressioni si escludono subito: «casa di cura», «casa di riposo», «a casa», «in casa». Nel piano 2026-2031 compaiono sette volte le «case della comunità», le nuove strutture sanitarie territoriali: parlano di servizi, non di dove abitano le persone.

**Il cibo.** Nei tre piani «sicurezza alimentare» compare 33, 21 e 40 volte. In italiano può voler dire avere cibo a sufficienza, che sarebbe il prerequisito di Ottawa. Ma nei piani della prevenzione vuol dire quasi sempre igiene degli alimenti e controlli veterinari. La parola «cibo», da sola, compare 0, 2 e 1 volta. Se «sicurezza alimentare» si contasse nel prerequisito del cibo, la categoria passerebbe da quasi nulla a una delle più presenti, per un errore di significato.

**Il lavoro.** Nei piani «lavoro» compare 81, 337 e 271 volte. Ma «luoghi di lavoro» ne copre 8, 78 e 77: è la prevenzione nei posti di lavoro, un programma a sé, che riguarda dove si interviene, non la condizione di chi lavora. E poi «tavolo di lavoro», in due piani, e «gruppo di lavoro», nel 2026-2031, che parlano del modo in cui il piano è organizzato. Il lavoro come prerequisito sta nelle parole «occupazione», «disoccupazione», «precarietà», e in poche altre.

Lo stesso ragionamento ha portato a lasciare fuori dal prerequisito dell'istruzione (P3) la scuola. «Scuola» e «scuole» ricorrono spesso nei piani, soprattutto negli ultimi due, ma quasi sempre come luogo in cui si fanno i programmi («Scuole che promuovono salute»), non come livello di istruzione delle persone. Dove si interviene è una domanda diversa, che richiederebbe un altro dizionario. Per la stessa ragione «istruzioni», al plurale, si esclude: sono quasi sempre istruzioni operative.

Dopo la lettura del capitolo 5, nel dizionario non resta nessuna forma «da leggere»: ognuna è diventata una forma che si conta, oppure si è divisa in espressioni che si contano ed espressioni che si escludono.

## Il dizionario è un file

Le definizioni stanno in un documento di testo, che si legge come un capitolo. Ma il dizionario che si usa per contare è una tabella, con una riga per ogni forma e tre colonne: la categoria, la forma, la regola.

| categoria | forma | regola |
|---|---|---|
| P2 | abitazione | conta |
| P2 | abitazioni | conta |
| P2 | disagio abitativo | conta |
| P2 | casa di riposo | esclusa |
| P4 | povertà alimentare | conta |
| P4 | sicurezza alimentare | esclusa |
| S1 | tabagismo | conta |

Il file si chiama `dizionario.csv` e si apre in qualunque foglio elettronico. Una tabella così si ordina, si filtra per categoria, si confronta con la versione precedente. La versione usata per i conteggi del libro ha 377 forme: 292 che si contano e 85 escluse. Sta per intero nella cartella `capitolo-4` dei materiali, perché un dizionario che non si conserva intero non si può controllare.

Prima di contare conviene fare un controllo che un occhio non fa: che due forme non si accavallino senza che una contenga l'altra. È successo con «consumo di sale» e «sale nel cibo», tutte e due nel dizionario, che in una frase dei piani («ridurre il consumo di sale nel cibo») si sovrapponevano su una parola. La regola della più lunga non sa che cosa fare, e l'occorrenza rischia di contare due volte. La soluzione è aggiungere l'espressione intera, «consumo di sale nel cibo». Il controllo lo fa il programma della cartella `capitolo-4`. Chi non programma lo fa a mano: scorre le forme di più parole, cerca quelle che hanno una parola in comune, come «sale» in questo caso, e per ogni coppia cerca nei testi, con Voyant, se le due compaiono una dopo l'altra.

## Le versioni si conservano tutte

Il dizionario di questo libro ha avuto sette versioni, che chiamo bozze. Ognuna è nata da un passaggio del lavoro, e ognuna sta nei materiali con la sua data.

1. **Bozza 1.** Le definizioni e le forme, scritte prima di contare.
2. **Bozza 2.** Le categorie aggiunte: il lavoro, l'ambiente, le dipendenze. 309 forme, di cui 39 da leggere.
3. **Bozza 3.** Dopo la lettura nel contesto (capitolo 5): nessuna forma da leggere, 353 forme. Anche alcune forme «sicure» si sono rivelate sbagliate, e sono state corrette.
4. **Bozza 4.** Dopo la rilettura di cento righe estratte a caso, confrontata con le decisioni del dizionario: cinque correzioni, 363 forme.
5. **Bozza 5.** L'accavallamento del sale, 364 forme.
6. **Bozza 6.** La parola «sostenibilità», che da sola non dice quasi mai qualcosa sull'ambiente: la regola rovesciata, nel capitolo 5. 374 forme.
7. **Bozza 7.** Due nuovi accavallamenti, nati proprio dalle forme aggiunte nella sesta, trovati preparando il conteggio del capitolo 6, e un terzo più vecchio, rimasto nascosto fino ad allora perché non spostava i conti. 377 forme.

Conservarle tutte serve a due cose. La prima: ogni bozza dà numeri un po' diversi, e chi legge può vedere quale decisione ha spostato il risultato, e di quanto. La seconda: chi non è d'accordo con una decisione può tornare alla bozza precedente, cambiare quella sola regola, e rifare il conto. Un dizionario è un insieme di scelte; conservarne la storia è il modo di porle in discussione, una per una.

## Che cosa tenere

- Il dizionario comincia da una domanda, detta in una frase. Poi ogni categoria si definisce con qualche frase, prima di scegliere le parole da contare: la definizione dice che cosa la categoria comprende e che cosa no, e decide i casi difficili.
- Si scrive prima di contare. I cambiamenti successivi hanno ciascuno una ragione scritta.
- Le categorie aggiunte a una definizione autorevole si dichiarano; quelle che restano a zero si tengono.
- Ogni forma si scrive per intero, in tutte le grafie; niente asterischi. Ogni occorrenza va in una categoria sola, e vince l'espressione più lunga.
- Ogni forma ha una regola: si conta, da leggere, si esclude. Le trappole si scrivono nel dizionario come le altre forme.
- Il dizionario è un file: si conserva intero, con tutte le sue versioni.

Il prossimo capitolo prende le parole da leggere e le guarda una per una, nelle frasi in cui compaiono.

## Per chi usa Python

Nella cartella `capitolo-4` dei materiali ci sono le bozze del dizionario: le prime due come testo, dalla seconda alla settima come tabella, con un file che dice che cosa cambia da una bozza all'altra e perché. C'è anche un programma che controlla un dizionario prima di usarlo: forme ripetute, forme contenute in altre (che la regola della più lunga deve risolvere) e forme che si accavallano senza contenersi.

## Fonti

- *Carta di Ottawa per la promozione della salute*, prima Conferenza internazionale sulla promozione della salute, Ottawa, 21 novembre 1986, Organizzazione mondiale della sanità; traduzione italiana di Giovanni Martini, Provincia autonoma di Trento, *Punto Omega*, nuova serie, n. 2/3, agosto 2000, pp. 28 sgg.
- J. Popay, M. Whitehead e D. J. Hunter, «Injustice is killing people on a large scale, but what is to be done about it?», editoriale, *Journal of Public Health*, 32, 2, 2010, pp. 148-149, doi:10.1093/pubmed/fdq029.
- P. J. Stone, D. C. Dunphy, M. S. Smith e D. M. Ogilvie, *The General Inquirer: A Computer Approach to Content Analysis*, Cambridge (Massachusetts), MIT Press, 1966.
- G. Manfrini e G. Martini, «Programmi in parole. Un'analisi lessicale», *l'Adige*, 26 ottobre 2003.

# 5. Leggere nel contesto

*Le concordanze, la lettura per gruppi e le regole che ne vengono*

Il dizionario del capitolo 4 ha lasciato in sospeso le parole a doppio senso, quelle segnate «da leggere». In ogni genere di documento ce ne sono: «sviluppo» in un programma elettorale può essere economico, sostenibile o dei bambini; «verde» in un piano urbanistico può essere un parco o il colore di una zona sulla mappa. Nei tre Piani della prevenzione le forme da leggere erano 39, e comparivano, tutte insieme, 2.664 volte.

Leggerle una per una vorrebbe dire settimane di lavoro. Questo capitolo insegna un modo più rapido, che non rinuncia a leggere: guardare le parole nelle righe in cui compaiono, accorgersi che quelle righe si ripetono, decidere una volta per ogni gruppo, e scrivere ogni decisione come una regola. Alla fine nel dizionario non resta nessuna forma da leggere: ognuna si conta, oppure si esclude, oppure si divide in espressioni che si contano ed espressioni che si escludono.

## Le concordanze

Il modo di leggere una parola nel contesto ha un nome antico: la **concordanza**. È l'elenco di tutte le volte in cui una parola compare in un testo, ognuna con le parole che la precedono e quelle che la seguono, una per riga, allineate in modo che la parola cercata stia sempre al centro. Si legge dall'alto in basso, e l'occhio vede subito che cosa c'è intorno.

Il nome è antico perché lo strumento è antico. La prima concordanza fu compilata a Parigi verso il 1230, dai frati domenicani del convento di Saint-Jacques guidati da Ugo di Saint-Cher: per ogni parola della Bibbia latina, l'elenco dei passi in cui compariva. Il nome viene da lì: mette insieme i passi che «concordano» in una parola. Settecento anni dopo, nel 1949, un gesuita italiano, Roberto Busa, convinse l'IBM ad aiutarlo a fare con le macchine la concordanza delle opere di Tommaso d'Aquino, l'*Index Thomisticus*: è considerato l'inizio del lavoro sui testi con il computer. Il riquadro di Voyant fa in un istante quello che ai domenicani costò anni.

In Voyant le concordanze stanno nel riquadro **Contesti**, in basso a destra. Si scrive la parola nella casella di ricerca del riquadro, e compare una tabella con quattro colonne: Documento, Sinistra, Parola, Destra. In fondo al riquadro un cursore, «contesto», decide quante parole si vedono per lato.

Tre righe di una concordanza di «ambiente» e «ambienti» nel piano 2020-2025, accorciate a cinque parole per lato:

| Sinistra | Parola | Destra |
|---|---|---|
| integrante di una strategia su | ambiente | e salute. Nel dicembre |
| salute e della sicurezza degli | ambienti | aperti e confinati |
| promuovere salute e benessere negli | ambienti | di lavoro. Garantire la sicurezza |

Le tre righe usano la stessa parola per tre cose diverse: l'ambiente come aria, acqua e suolo; i luoghi in generale; i posti di lavoro.

## Quanto contesto

La prima decisione è quanto testo guardare per lato. Con poche parole la riga si legge in fretta, ma spesso non basta per capire. Nella prova del libro con la parola «sostenibilità» (la si racconta alla fine del capitolo) le righe avevano dodici parole per lato, e su una di queste ho cambiato idea solo leggendone quaranta: il passo sembrava parlare di programmi, e parlava invece di igiene degli edifici e di materiali a basso impatto.

La regola che ne ho ricavato: trenta-quaranta parole per lato. È più di una riga di libro, ma è quanto serve per vedere la frase intera, e spesso quella prima.

## Leggere per gruppi

Le righe di una concordanza non sono tutte diverse. I documenti di un ente ripetono le stesse espressioni, a volte decine di volte. Nel piano 2020-2025 «luoghi di lavoro» compare 78 volte, «ambiente e salute» 46, «ambienti di vita» 34. Nella concordanza di «ambiente», quindi, ci sono 46 righe che hanno a destra della parola le stesse due parole, «e salute», e che vogliono dire tutte la stessa cosa: l'ambiente fisico, l'aria, l'acqua, il suolo, e i suoi effetti sulla salute. Dopo averne lette alcune lo si sa, e le altre non aggiungono niente. La decisione si prende una volta sola per tutto il gruppo, invece di quarantasei volte, una per riga; delle righe restanti basta scorrere che dicano davvero la stessa cosa.

Per vedere i gruppi si ordinano le righe secondo le parole che vengono subito dopo quella cercata. Così, nella concordanza di «ambiente» e «ambienti», le righe con «ambiente e salute» e quelle con «ambienti di vita» si mettono una sotto l'altra, e i gruppi grandi si vedono a colpo d'occhio.

Il lavoro procede in tre passi.

1. **I gruppi grandi.** Per ogni parola si guarda che cosa vuol dire di norma, nei gruppi che si ripetono di più. Se «ambiente» è quasi sempre l'aria, l'acqua, il suolo, la norma è che si conta.
2. **Le eccezioni.** I gruppi che non seguono la norma si scrivono come espressioni a parte, con la regola opposta. «Ambiente formativo», «ambiente sociale», «ambiente favorevole» non parlano dell'aria e dell'acqua: si escludono.
3. **I gruppi piccoli e i casi incerti.** Quello che resta si legge una riga per volta.

Con questo metodo le 2.664 occorrenze dei tre piani sono diventate poche decine di decisioni. Il dizionario è passato dalla seconda alla terza bozza: da 309 forme, di cui 39 da leggere, a 353 forme, nessuna da leggere.

## Dalle letture alle regole

Ogni decisione è una regola, e ogni regola ha una ragione, scritta in un file accanto al dizionario. Qualche esempio dai piani.

| Parola | Di norma | Eccezioni | Perché |
|---|---|---|---|
| lavoro, lavoratori | si esclude | | tutti i gruppi grandi sono la sicurezza nei posti di lavoro, non il lavoro come condizione |
| ambiente, ambientale | si conta | ambiente formativo, sociale, favorevole | di norma è l'ambiente come aria, acqua e suolo: «ambiente e salute», «impatto ambientale» |
| alimentare | si esclude | abitudini, consumi, educazione alimentare: vanno all'alimentazione | di norma è la sicurezza degli alimenti: «settore alimentare», «filiera» |
| casa | si esclude | «case particolarmente affollate» | quasi sempre incidenti domestici e percorsi casa-scuola |
| fragile, fragilità | si esclude | gruppi fragili, fasce più fragili | quasi sempre la fragilità dell'anziano, non lo svantaggio sociale |

La colonna «Perché» non è un ornamento. Chi legge il libro può non essere d'accordo con una decisione: per esempio, può pensare che escludere tutte le occorrenze di «lavoro» tolga troppo alla categoria del lavoro. Con la ragione scritta sa che cosa discutere, e con il dizionario intero dei materiali può cambiare quella sola regola e rifare il conto.

## Rileggere dopo qualche settimana

Le letture sono giudizi, e un giudizio dato da una persona sola resta il suo. Un controllo semplice, però, aiuta chi ha letto. Dopo qualche settimana, quando le singole risposte non si ricordano più, si rileggono alcune decine di righe già decise, senza guardare che cosa si era scritto; per non scegliere quelle che si ricordano meglio, se ne prende una ogni dieci. Poi si confronta. Dove si è cambiato idea, la regola non era abbastanza chiara: la si riscrive, con la sua ragione.

Io l'ho fatto su cento righe, due settimane dopo la prima lettura. Ho cambiato idea su ventuno, circa la metà su tre temi: le dipendenze, l'acqua, la sicurezza in casa. Per ciascuno ho scritto la regola in modo più chiaro. Il dizionario non è cambiato, perché contava già così.

## Anche le parole sicure sbagliano

Le parole che il dizionario contava senza leggerle, perché sembravano avere un significato solo, vanno controllate anche loro, su un campione. Nei piani ne sono uscite quattro sorprese.

- «Clima», nel piano 2014-2018, era sempre il «clima scolastico» (compare due volte), cioè l'atmosfera nelle classi, non il clima del pianeta.
- «Abitazione» compariva nella «civile abitazione» degli incidenti domestici, che riguarda il luogo dell'incidente e non la condizione abitativa.
- «Precarie» compariva in «condizioni di salute precarie», che non c'entrano con il lavoro precario.
- «Alloggi precari» veniva contato due volte, nella casa e nel lavoro.

L'errore più insidioso è quello che non si cerca. Le forme «sicure» si contano senza leggerle, e se una di esse sbaglia, l'errore entra nel numero finale senza che nessuno lo veda: nel piano 2014-2018 l'atmosfera delle classi sarebbe stata contata nella categoria dell'eco-sistema, come se parlasse del clima del pianeta. Per questo conviene leggere anche le forme sicure, su un campione, con la stessa cura delle altre. Costa poco, perché basta una parte delle righe, ed è l'unico modo di accorgersi di questi errori prima che diventino un risultato.

## Un esempio intero: «sostenibilità»

Il metodo si capisce meglio seguendo una parola dall'inizio alla fine. «Sostenibilità» compare 89 volte nei tre piani: 12, 42 e 35. Il dizionario la metteva nella categoria della continuità delle risorse (P7), e la contava, salvo alcune espressioni escluse come «sostenibilità economica» e «sostenibilità del sistema».

Ho preparato le 89 righe in un foglio elettronico: una riga per occorrenza, numerata, con le parole prima, la parola, le parole dopo, e accanto una colonna vuota. La domanda era una sola: in questo passo «sostenibilità» parla delle risorse naturali (Sì) o di soldi e organizzazione (No)? Le righe erano ordinate secondo le parole dopo, così che le frasi simili stessero vicine.

Il foglio si prepara così, senza programmare.

1. Nel riquadro Contesti di Voyant si cerca la parola e si porta il cursore «contesto» a trenta-quaranta parole.
2. Si porta il mouse sulla barra in cima al riquadro e si fa clic sull'icona per esportare. Nella finestra **Esporta**, nella sezione «esporta i dati correnti», si sceglie la voce rimasta in inglese **export all available data as tab separated values (text)**, che esporta tutte le righe con il contesto scelto. Si scarica un file di testo, di solito `trombone.txt`.
3. Il file si rinomina con l'estensione `.tsv`, per esempio `contesti.tsv`. L'estensione è la parte del nome che sta dopo il punto, e dice ai programmi che cosa contiene il file: `.txt` un testo qualunque, `.tsv` una tabella con le colonne separate da tabulazioni, che il foglio elettronico sa dividere in colonne. In Windows, se le estensioni dei file non si vedono, le si mostra dal menu Visualizza di Esplora file.
4. Il file non si apre con un doppio clic, che a volte lo apre come un testo da leggere. Si apre prima un foglio vuoto di LibreOffice Calc, e da lì File → Apri: si sceglie `contesti.tsv` e, come tipo di file, **Testo CSV**. Nella finestra **Importazione testo** si sceglie il set di caratteri **Unicode (UTF-8)** e, come separatore, la sola **Tabulazione**.
5. Il foglio ha cinque colonne: **DocIndex**, il documento, numerato da 0 nell'ordine in cui i testi sono stati caricati; **Position**, la posizione nel documento; **Left**, le parole prima; **Middle**, la parola; **Right**, le parole dopo.
6. Si ordina con Dati → Ordina: si ordinano le righe, secondo la colonna **Right**, in ordine crescente, facendo attenzione che la riga dei titoli sia riconosciuta come tale e resti in cima.
7. Si inserisce a sinistra una colonna, la si intitola «N.», si scrive 1 nella prima riga e si trascina il quadratino in basso a destra della cella fino all'ultima riga: LibreOffice numera da solo. A destra si aggiunge una colonna per le risposte.

Il numero viene dopo l'ordinamento, perché segua l'ordine di lettura. Da quel momento ogni riga ha un nome, e si può annotare e citare.

Ho risposto a 88 righe su 89, e ho detto Sì a 44. Il dizionario, sulle stesse righe, diceva Sì a 66. Delle righe in cui eravamo in disaccordo, quasi tutte avevano la stessa forma: la parola «sostenibilità» da sola, che il dizionario contava e io no. Leggendole si vedeva perché: «sostenibilità degli interventi», «sostenibilità di quanto precedentemente pianificato», «sostenibilità del welfare». Nella maggior parte dei passi la parola voleva dire che una cosa si può fare e pagare, non che rispetta le risorse naturali. Rileggendo quelle righe ho cambiato anche otto mie risposte: alla fine i Sì erano 50.

La correzione non è stata aggiungere altre esclusioni, ma **rovesciare la regola**. Prima la parola contava, salvo le espressioni escluse; dopo, la parola da sola non conta, e contano solo gli accostamenti che parlano di ambiente: «sostenibilità ambientale», «obiettivi di sostenibilità», «sostenibilità ed eco-compatibilità», «eco-sostenibilità» e poche altre. È la sesta bozza del dizionario.

Ci sono dunque due modi di scrivere la regola di una parola. «Si conta, salvo eccezioni» va bene quando la parola, in quei documenti, ha quasi sempre il senso che si cerca. «Si conta solo in certe espressioni» va bene quando la parola è usata in tanti sensi diversi, o in nessun senso preciso.

Con la regola rovesciata il dizionario e io eravamo d'accordo su 80 righe su 88. Le otto rimaste avevano una cosa in comune: erano elenchi. «Equità, resilienza e sostenibilità»; «efficacia, sostenibilità, equità». In quelle righe la parola non dice niente di preciso, né sull'ambiente né sui soldi: sta lì perché suona bene accanto alle altre. Nessuna regola sulle parole vicine può decidere quei casi, e neppure chi legge sa decidere con sicurezza: rileggendo la stessa riga, può dare una volta una risposta e una volta l'altra. Li ho lasciati fuori dal conteggio, e li dichiaro come un limite del metodo. Sono il primo incontro del libro con le parole che il capitolo 7 chiama **parole prezzemolo**: quelle che stanno bene dappertutto, e proprio per questo non dicono niente.

## Che cosa tenere

- Le parole a doppio senso si leggono nelle concordanze, con trenta-quaranta parole per lato.
- Le righe si ordinano secondo le parole dopo: i gruppi che si ripetono si decidono una volta sola.
- Ogni decisione diventa una regola del dizionario, con la sua ragione scritta in un file accanto.
- Anche le forme «sicure» si controllano su un campione.
- Quando una parola è usata in troppi sensi, la regola si rovescia: si conta solo in certe espressioni.
- I casi che nessuna regola può decidere si lasciano fuori, e si dichiarano.

Con un dizionario senza più forme da leggere si può contare. È il capitolo 6.

## Per chi usa Python

Nella cartella `capitolo-5` dei materiali c'è un programma che, per ogni forma da leggere, conta i gruppi delle due parole prima e delle due parole dopo in tutti i documenti, e scrive le concordanze con il numero di parole per lato che si sceglie. C'è anche il file delle letture, con le decisioni e le loro ragioni, e il foglio delle 89 righe di «sostenibilità» con le mie risposte.

## Fonti

- S. Sinclair e G. Rockwell, *Voyant Tools*, il riquadro Contesti: <https://voyant-tools.org>
- I tre Piani nazionali della prevenzione: si vedano le Fonti del capitolo 2.

# 6. Contare e confrontare

*Il dizionario intero contato con Voyant e con un foglio elettronico, i tre Piani nazionali a confronto, e come cambia la risposta quando cambia il modo in cui è costruito il numero*

Dopo la lettura del capitolo 5, nel dizionario non resta nessuna forma da leggere: ognuna si conta o si esclude. Si può contare.

Il risultato che si cerca si dice in una frase: per ogni piano, quante volte ogni mille parole il testo parla di prerequisiti della salute, e quante di stili di vita. Per arrivarci servono due strumenti già incontrati. Voyant conta quante volte compare ogni forma del dizionario in ogni piano; un foglio elettronico mette insieme quei conteggi secondo le regole del dizionario e fa le divisioni. Il capitolo segue quest'ordine: prima Voyant, poi il foglio, poi i numeri e quello che dicono.

Il metodo vale per qualunque dizionario e qualunque insieme di documenti. L'esempio è quello del libro: il dizionario dei prerequisiti e degli stili di vita, nella sua settima versione (377 forme), sui tre Piani nazionali della prevenzione.

## Chiedere i conteggi a Voyant con un collegamento

Nel capitolo 3 lo strumento **Parole del Documento** di Voyant, nella linguetta accanto agli Andamenti, ha dato le volte di una parola in ogni documento. Nella sua casella di ricerca si possono scrivere anche molte forme, separate da virgole, e Voyant risponde con una riga per ogni forma in ogni documento. Con poche forme è la strada più semplice, e il capitolo 7 la userà per 35 parole. Con le 377 forme del dizionario la casella non regge: ogni forma diventa un'etichetta, le etichette coprono lo strumento e la pagina si blocca.

Per il dizionario intero si fa a Voyant la stessa domanda in un altro modo: con un **collegamento**.

Ogni pagina che si apre nel browser ha un indirizzo, quello scritto nella barra in alto. Di solito l'indirizzo dice soltanto quale pagina aprire. Ma può anche portare con sé una domanda: quando si cerca qualcosa con un motore di ricerca, per esempio, nella barra compaiono, dopo il nome del sito, le parole cercate. Anche Voyant accetta domande scritte così. Il collegamento di questo capitolo è un indirizzo che porta a Voyant, cioè al sito voyant-tools.org oppure, per chi l'ha installato, a Voyant Server sul proprio computer, e contiene tre cose:

- **quale corpus**: i tre piani già caricati in Voyant, riconosciuti dal codice che Voyant assegna loro al momento del caricamento;
- **quale strumento**: Parole del Documento;
- **quali forme**: tutte quelle del dizionario, una dopo l'altra.

Aperto il collegamento, Voyant fa il conto e risponde, ma non con la solita schermata a riquadri: con una pagina di solo testo, una riga per ogni forma trovata in ogni piano, con il numero di volte. È la stessa tabella dello strumento Parole del Documento, scritta in modo da poterla copiare in un foglio elettronico.

I collegamenti non si scrivono a mano. Li prepara una pagina dei materiali, nella cartella `capitolo-6`: `Prepara i collegamenti.html`. La pagina ha bisogno di sapere una cosa sola, quale corpus contare, e la ricava dall'indirizzo che Voyant mostra nella barra del browser dopo aver caricato i testi. È un indirizzo che contiene la parola `corpus=` seguita da una serie di lettere e cifre, come `voyant-tools.org/?corpus=2e0b7306…`: quella serie è il codice del corpus. Se si caricano testi diversi, il codice cambia, e i collegamenti si preparano di nuovo.

I collegamenti sono due, perché un indirizzo con tutte le 377 forme è troppo lungo e Voyant lo rifiuta. La pagina divide il dizionario in due metà, e prepara un collegamento per ciascuna.

In pratica:

1. in Voyant si caricano i tre piani, con i Limiti di parola semplici (capitolo 2), e si copia l'indirizzo che compare nella barra del browser;
2. si apre `Prepara i collegamenti.html` con un doppio clic: si apre nel browser, come una pagina web. Si incolla l'indirizzo nella casella e si fa clic su **Prepara**. Compaiono due collegamenti, **Prima metà** e **Seconda metà**;
3. si fa clic su **Prima metà**. Si apre la pagina di solo testo: si seleziona tutto il testo e lo si copia. Si apre il foglio elettronico dei materiali, `Dizionario in Voyant`, e si incolla nel foglio **Incolla qui**, dalla cella A1. Se LibreOffice apre la finestra **Importazione testo**, si sceglie come separatore la sola **Tabulazione**, come nel capitolo 5;
4. si fa lo stesso con **Seconda metà**, incollando nella prima riga vuota sotto la prima metà.

## Il foglio fa il resto, a vista

Voyant conta ogni forma per conto suo. Quando trova «ambienti di vita», conta l'espressione, e conta anche la parola «ambienti» che sta dentro. Il dizionario vuole invece che ogni occorrenza finisca in una categoria sola, quella dell'espressione più lunga (capitolo 4). Il foglio elettronico serve a questo: toglie i doppi conteggi, somma le forme di ogni categoria e divide per le parole di ogni piano.

Un esempio. Nel piano 2020-2025 Voyant trova «ambienti» 106 volte. Ma 34 volte la parola sta dentro «ambienti di vita», che si conta nell'ambiente; 8 volte dentro «ambienti di lavoro» e 5 dentro «ambienti favorevoli», che si escludono. Queste 47 volte appartengono alle tre espressioni, ciascuna con la sua regola, e ad «ambienti» da sola restano 106 − 47 = 59 volte. Il foglio chiama questo numero il **netto** della forma: le volte in cui compare da sola, e non dentro un'espressione più lunga del dizionario.

Il foglio fa la stessa sottrazione per tutte le 377 forme. Le formule che la fanno sono già scritte nelle celle del foglio dei materiali: chi lo usa incolla le pagine di Voyant e legge i risultati, senza scrivere nessuna formula. Ogni numero resta in una cella e si può ricontrollare a mano; per questo si dice che il foglio lavora a vista.

I risultati stanno nel foglio **Risultati**. In cima ci sono quattro controlli. I primi tre verificano da sé che i dati incollati siano completi e in ordine: uno, per esempio, guarda che siano state incollate tutte e due le metà. Se tutto torna, accanto al controllo compare OK; se no, compare un avvertimento che dice che cosa non torna. I numeri si leggono solo quando tutti e tre dicono OK. Di solito un avvertimento vuol dire che una delle due pagine manca o è stata incollata due volte, e basta rifare l'incolla; il LEGGIMI della cartella spiega che cosa fare negli altri casi.

Il quarto controllo confronta i risultati con quelli del libro. Con i testi del libro dice «uguale al libro», e i numeri sono gli stessi del programma in Python dei materiali. Con testi copiati da sé può dire «diverso dal libro», ed è normale: basta un taglio un po' diverso per spostare qualche occorrenza. In questo caso, nel foglio Risultati, si scrivono nelle tre celle gialle le parole di ogni piano, come le dà il Sommario di Voyant (capitolo 3).

Il foglio è preparato per il dizionario del libro. Chi scrive un dizionario suo trova nel LEGGIMI che cosa fare.

## I numeri

Ecco i risultati, ogni mille parole.

| | 2014-2018 | 2020-2025 | 2026-2031 |
|---|---:|---:|---:|
| **Prerequisiti, tutti** | 5,94 | 11,17 | 9,85 |
| di cui l'ambiente | 4,82 | 7,72 | 5,14 |
| di cui i prerequisiti sociali ed economici | 1,12 | 3,45 | 4,71 |
| **Stili di vita, tutti** | 5,66 | 7,14 | 8,86 |

L'ambiente comprende qui l'ambiente di vita, la categoria che ho aggiunto alla Carta di Ottawa (capitolo 4), e i due prerequisiti della Carta che lo riguardano, l'eco-sistema e le risorse. I prerequisiti sociali ed economici sono gli altri: la pace, la casa, l'istruzione, il cibo, il reddito, l'equità, più il lavoro e le parole generali.

Che cosa dice la tabella, senza andare oltre quello che i numeri reggono:

- **contando l'ambiente**, i piani parlano di prerequisiti più che di stili di vita, in tutti e tre i piani;
- **senza l'ambiente**, il rapporto si rovescia: gli stili di vita pesano cinque volte i prerequisiti sociali ed economici nel 2014-2018, circa il doppio nei due piani seguenti;
- **fra i prerequisiti sociali ed economici**, la parte maggiore è l'equità, che cresce da un piano all'altro, da 0,44 a 3,88 ogni mille parole. Casa, istruzione, cibo, reddito e lavoro, messi insieme, restano fra mezza volta e poco più di una volta ogni mille parole (0,57, 1,06 e 0,68); il cibo come condizione di vita non compare mai.

Un dettaglio mostra che anche il dizionario sbaglia. La pace, tenuta nel dizionario sapendo che sarebbe rimasta quasi a zero (capitolo 4), nel piano 2020-2025 conta una volta: è la parola «guerre», in una frase che dice che la zanzara causa più morti «di omicidi, guerre ed attacchi da animali messi insieme». Nei totali non cambia niente. Ma l'errore si vede solo perché ogni forma del dizionario è scritta, e la si può cercare nel testo.

## Come cambia la risposta

Il conteggio non dà una risposta sola: dà la risposta che corrisponde alle scelte fatte nei capitoli precedenti. Due pesano più delle altre.

**Che cosa si mette fra i prerequisiti.** È la scelta che pesa di più. Con l'ambiente, la risposta è che i piani parlano più di prerequisiti che di stili di vita; senza, è che parlano molto più di stili di vita. Le due frasi sono vere tutte e due, ciascuna con il suo dizionario. Chi legge un numero di questo genere deve chiedere prima di tutto che cosa c'è dentro.

**Lo schema del documento.** L'equità passa da 0,44 a 3,88 ogni mille parole, e una parte della crescita viene dal modo in cui i piani sono costruiti. Dal 2020 ogni programma del Piano ha una voce sull'equità (capitolo 2). Nel piano 2026-2031 la parola «equità» compare 230 volte: 49 volte è da sola su una riga, come titolo di una voce o di una tabella, e molte altre è dentro formule che si ripetono identiche, come «per la strategia equità» (26 volte). Il conteggio misura anche lo schema del documento, non solo le intenzioni di chi lo scrive. Che cosa ci sia dietro quelle voci, se impegni precisi o formule, il numero non lo dice: lo dice la lettura, e il capitolo 7 ne dà gli strumenti.

Le altre scelte pesano poco. Le correzioni del dizionario, dopo la lettura nel contesto, hanno spostato i numeri di meno di tre decimi ogni mille parole; lo strumento con cui si estrae il testo, di poche occorrenze per piano, al massimo tre (capitolo 2). Si dichiarano lo stesso.

Il numero, insomma, dipende dal modo in cui è costruito. Il libro lo mostra, scelta per scelta, perché chi legge possa rifare il conto con scelte diverse e vedere se la risposta regge.

## Che cosa tenere

- Il dizionario intero si chiede a Voyant con un collegamento: un indirizzo che contiene il corpus, lo strumento e le forme, e che dà come risposta una pagina di solo testo da copiare nel foglio. I collegamenti li prepara la pagina dei materiali.
- Nel foglio, a ogni forma si tolgono le volte in cui sta dentro un'espressione più lunga: resta il netto.
- I controlli sui dati incollati devono dare tutti OK prima di leggere i risultati.
- Il risultato dipende soprattutto da che cosa si mette nelle categorie e dallo schema del documento: tutto si dichiara.

## Per chi usa Python

Nella cartella `capitolo-6` dei materiali c'è il programma che conta il dizionario sui testi: legge `dizionario.csv`, fa vincere l'espressione più lunga, e scrive per ogni piano e categoria le occorrenze e le volte ogni mille parole. Dà gli stessi numeri del foglio elettronico.

## Fonti

- S. Sinclair e G. Rockwell, *Voyant Tools*, lo strumento Parole del Documento: <https://voyant-tools.org>
- I tre Piani nazionali della prevenzione: si vedano le Fonti del capitolo 2.

# 7. Dire poco

*Le formule e le parole prezzemolo dei documenti pubblici*

I capitoli dal 2 al 6 hanno contato parole decise prima: un dizionario, scritto in anticipo, delle parole che parlano dei prerequisiti della salute e di quelle che parlano degli stili di vita. Questo capitolo cambia direzione, e cerca il modo in cui un certo genere di documenti riesce a dire poco: le formule che ripete, le parole di moda che usa come addobbo. Ci arriva per due strade, che si completano: una parte dai testi e chiede loro che cosa ripetono; l'altra parte da un elenco e ne misura il peso.

L'esempio resta quello del libro, i piani della sanità. Ma dire poco non è una specialità della sanità: le formule fatte e le parole di moda si trovano nei documenti pubblici di ogni settore, e gli strumenti di questo capitolo si usano allo stesso modo su tutti.

## Il brigadiere

Il 3 febbraio 1965 Italo Calvino scrisse sul *Giorno* un articolo intitolato «Per ora sommersi dall'antilingua», che nelle raccolte dei suoi saggi diventò «L'antilingua». Comincia con un brigadiere davanti alla macchina da scrivere. L'interrogato racconta: «Stamattina presto andavo in cantina ad accendere la stufa e ho trovato tutti quei fiaschi di vino dietro la cassa del carbone». Il brigadiere, impassibile, scrive: «Il sottoscritto, essendosi recato nelle prime ore antimeridiane nei locali dello scantinato per eseguire l'avviamento dell'impianto termico, dichiara d'essere casualmente incorso nel rinvenimento di un quantitativo di prodotti vinicoli, situati in posizione retrostante al recipiente adibito al contenimento del combustibile […]».

L'antilingua, per Calvino, è «l'italiano di chi non sa dire ho "fatto", ma deve dire "ho effettuato"», e la parlano «avvocati e funzionari, gabinetti ministeriali e consigli d'amministrazione». Chi la usa vuole far capire una cosa sola: «la mia "funzione" è ben più in alto delle cose che dico e che faccio». In inglese George Orwell aveva descritto lo stesso fenomeno vent'anni prima, in *Politics and the English Language* (1946).

Il brigadiere mostra il primo di tre modi di dire poco, che fanno da mappa a questo capitolo.

- La **formula**: un'espressione fatta, che suona seria e si può mettere ovunque («finalizzato a», «porre in essere»). Il vuoto sta nella formula. Per trovarle si costruisce un generatore, come si vedrà.
- La **parola prezzemolo**: una parola di moda che sta bene dappertutto, «come il prezzemolo», e costituisce una forma di addobbo anziché di impegno («sinergia», «governance»). Il vuoto sta nella parola. Per trovarle si usa un dizionario.
- La **frase del coach**: parole concrete, nessuna formula, nessun prezzemolo, e la frase non dice niente lo stesso. Nessuno strumento la trova; se ne parla in fondo al capitolo.

## Il Generatore del 1980

Nei primi anni Ottanta due epidemiologi, Marco Marchi dell'Università di Pisa e Piero Morosini dell'Istituto Superiore di Sanità, raccolsero le espressioni più ricorrenti dei piani sanitari di quegli anni e le misero in una tavola. La tavola ha sette colonne (un soggetto, un verbo e cinque complementi) e dieci righe. Si prende un pezzo da ogni colonna, da qualunque riga, e si leggono di seguito:

> Il quadro normativo prefigura il superamento di ogni ostacolo e/o resistenza passiva al di là delle contraddizioni e difficoltà iniziali, attualizzando e concretizzando, in un ambito territoriale omogeneo, ai diversi livelli, un indispensabile salto di qualità.

La frase suona come un piano sanitario, e non dice niente. Con dieci pezzi per sette colonne le frasi possibili sono dieci milioni. La chiamarono *Generatore automatico dei piani sanitari*.

La storia l'ha raccontata Claudio Maria Maffei, che c'era, sul blog di *Epidemiologia & Prevenzione* nel giugno 2026. L'idea nacque nel novembre 1980 a Montecatini Terme, durante un seminario sulla formazione dei dirigenti delle Unità sanitarie locali; poi Marchi e Morosini la portarono avanti da soli. Il Generatore finì sul *Corriere della Sera* e perfino in un gioco, *Il Tubolario*. Piero Morosini, epidemiologo importante e valente, era un amico. Ne ricordo l'intelligenza, la genialità e una simpatia prorompente; nel 1995 era fra i relatori alla presentazione del progetto di Piano sanitario della Provincia di Trento, come ho raccontato in *Merita un Cenno*. Del Generatore ricordo anche l'articolo del *Corriere*.

Maffei la ricordava per una ragione: il nuovo Piano sanitario nazionale, scriveva, mostra «un generatore automatico che si è rinnovato nelle espressioni, ma non nel metodo». È un'affermazione che si può controllare.

Il primo controllo è il più semplice: si cercano le espressioni della tavola del 1980 nei documenti di oggi. Quasi non ci sono più, e quel poco che resta è lingua comune: «ai diversi livelli», «quadro normativo». Maffei aveva ragione sulla prima metà della frase: le espressioni si sono rinnovate. Per vedere se il metodo è rimasto lo stesso serve un generatore di oggi, ricavato dai documenti stessi. È la svolta del capitolo: invece di partire da un elenco, si chiede ai testi che cosa ripetono.

## Un generatore di oggi

Un generatore si può costruire per qualunque genere di documenti, purché se ne abbiano almeno tre esemplari: i programmi di una lista in tre elezioni, le relazioni annuali di un ente in tre anni, i piani di tre Comuni sullo stesso tema. Il lavoro ha tre passi. Il primo lo fa lo strumento: trova le espressioni che tornano in tutti i documenti. Il secondo lo fa chi legge: decide quali di quelle espressioni sono formule. Il terzo è la tavola.

Nell'esempio del libro i documenti sono i tre Piani nazionali della prevenzione, e il risultato è il Generatore 2026.

### Primo passo: le espressioni che tornano

Si cercano le espressioni di due, tre, quattro o cinque parole che compaiono almeno tre volte in ciascuno dei documenti. La soglia di tre volte è una scelta: con due le espressioni erano circa il doppio, e quasi tutte di passaggio; con tre resta ciò che il genere ripete davvero. La condizione «in ciascuno» è quella che conta: un'espressione frequente in un documento solo è il tema di quel documento; un'espressione che torna in tutti è un'abitudine del genere.

Senza programmare servono Voyant e un foglio elettronico. Lo strumento Sintagmi di Voyant (in inglese *Phrases*), nella linguetta accanto al Sommario, elenca le espressioni ripetute di un documento, con quante volte compaiono. Si chiede l'elenco completo un documento per volta, perché la colonna che dà i conteggi di tutti i documenti insieme non è affidabile, e lo si chiede con tre collegamenti che prepara una pagina dei materiali (cartella `capitolo-7`), come nel capitolo 6. I tre elenchi si incollano nel foglio elettronico dei materiali, uno per linguetta. Il foglio tiene le espressioni presenti in tutti e tre, scarta quelle che cominciano o finiscono con una parola vuota («di», «della», «per»), e le mette in ordine. Ha anche dei controlli: se uno segnala una differenza, di solito un elenco è stato incollato nella cella sbagliata.

Prima di cominciare va controllato un punto del capitolo 2: le testatine. Se un documento ripete il proprio titolo in cima a ogni pagina, quel titolo diventa l'espressione più ripetuta del documento, e si conta l'impaginazione invece del testo. Nel Piano sanitario nazionale 1998-2000 «Piano Sanitario Nazionale» compare 141 volte, e 97 di queste sono una riga da sola in cima a una pagina.

Nei tre Piani della prevenzione le espressioni presenti almeno tre volte in tutti e tre sono 275. Alcune sono pezzi di un'espressione più lunga dello stesso elenco, come «salute in tutte» dentro «salute in tutte le politiche», e si scartano a vista. Ne restano circa 240: le 240 su cui ho lavorato sono quelle del programma dei materiali, che toglie i pezzi con una regola.

### Secondo passo: quali sono formule

Fra le espressioni ripetute ci sono formule, ma anche nomi di enti, termini tecnici e lingua comune. Lo strumento non le distingue: le distingue chi legge, con una regola scritta prima. La regola che ho usato chiede a ogni espressione di superare tre prove:

1. **Suona bene**: dà un'impressione di serietà, di modernità o di impegno.
2. **Non dice che cosa si fa**: da sola non indica chi deve fare che cosa, quando, in che misura, né come si saprà se è stato fatto.
3. **Si può spostare**: potrebbe stare, senza cambiare una parola, in un documento su tutt'altro argomento, i trasporti, la scuola, il turismo.

Se le supera tutte e tre, è una formula. Non lo è se ha un significato tecnico preciso («coperture vaccinali»), se nomina un ente, un luogo o un gruppo di persone («luoghi di lavoro»), se è lingua comune senza pretese («per quanto riguarda»). Si giudica l'uso, non l'origine: un concetto con una storia seria («presa in carico», «salute in tutte le politiche») diventa una formula se il documento lo ripete senza mai dire che cosa si farà.

In pratica, nel foglio elettronico, accanto all'elenco delle espressioni si aggiunge una colonna, e per ogni espressione vi si scrive la risposta alla domanda «è una formula?»: **Sì** se supera tutte e tre le prove, **No** se ne manca anche una sola. Sulle 240 espressioni ho risposto Sì a 41.

### Terzo passo: la tavola

La tavola del Generatore 2026 ha sei righe e sette colonne, come quella del 1980: un soggetto, un verbo, un oggetto, un modo, una coppia di gerundi, una circostanza, un oggetto finale. Le frasi possibili sono 279.936.

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 1 | La strategia nazionale | promuove | la presa in carico | secondo le buone pratiche, | favorendo e promuovendo | a livello regionale | la sicurezza delle strade |
| 2 | Il quadro delle linee di indirizzo | favorisce | l'adozione di stili di vita salutari | in coerenza con le linee guida, | rafforzando e integrando | a livello centrale | l'attuazione del piano d'azione |
| 3 | L'approccio delle politiche intersettoriali | garantisce | la valutazione degli impatti sulla salute | per migliorare la qualità, | garantendo e valorizzando | con gli operatori sanitari | il miglioramento dell'ambiente di vita |
| 4 | L'integrazione delle strategie di prevenzione | sviluppa | la pratica regolare dell'attività fisica | per ridurre i fattori di rischio, | sviluppando e potenziando | con i portatori di interesse | le misure di prevenzione |
| 5 | Il sistema di monitoraggio e valutazione | sostiene | la preparazione e risposta alle emergenze infettive | a fronte dell'invecchiamento della popolazione, | assicurando e orientando | per tutto il ciclo di vita | la valutazione e gestione del rischio |
| 6 | La valutazione di impatto | implementa | la qualità dell'aria | in termini di impatto sanitario, | diffondendo e facilitando | attraverso i flussi informativi | le attività di vigilanza e controllo |

Una frase:

> Il quadro delle linee di indirizzo garantisce la valutazione degli impatti sulla salute secondo le buone pratiche, rafforzando e integrando con i portatori di interesse le attività di vigilanza e controllo.

In fondo a ogni frase si può aggiungere, dopo una virgola, «con particolare attenzione» a qualcosa: allo stress lavoro correlato, all'aria indoor. È un'espressione che i piani usano spesso, e che si attacca a qualunque cosa.

Le espressioni della tavola vengono tutte dalle 41 formule, e ognuna compare una volta sola. Per comporla servono anche verbi, gerundi e parole di raccordo: i verbi e i gerundi vengono dai piani, e così, dove si poteva, le parole di raccordo, prese dalle frasi in cui l'espressione compare; alcune le ho aggiunte io («secondo le», «per ridurre», «a fronte dell'»). Ciò che si aggiunge di proprio si dichiara.

## Due generi a confronto

Un generatore descrive un genere. Per vedere che cosa ha di proprio, lo si confronta con quello di un altro genere, costruito allo stesso modo. Nell'esempio ho costruito il generatore dei tre Piani sanitari nazionali dal 1998 al 2008. Le formule comuni ai due generi sono cinque, fra cui «linee guida», «stili di vita», «fattori di rischio». Quelle dei soli Piani sanitari parlano di servizi: «livelli essenziali di assistenza», «liste di attesa», «prestazioni sanitarie». Quelle dei soli Piani della prevenzione parlano di gestione e di governo, in parte con parole tradotte dall'inglese: «portatori di interesse» (*stakeholder*), «buone pratiche» (*good practices*), «ciclo di vita» (*life course*). Qui però genere ed epoca cambiano insieme, perché i Piani sanitari sono più vecchi: per separarli bisognerebbe confrontare documenti di genere diverso scritti negli stessi anni.

Alla fine della codifica conviene rileggere insieme le espressioni gemelle, quelle che differiscono per una parola sola. Così ho trovato due mie sviste: avevo risposto Sì a «livello locale» e No a «livello regionale» e «livello nazionale», che si usano allo stesso modo.

## Dalle formule alle parole

Il Generatore parte dai testi; il dizionario delle parole prezzemolo parte da un elenco scritto prima e ne misura il peso. Anche il Generatore, del resto, trova «da sé» solo il primo passo: le espressioni candidate le propone la ripetizione, quali siano formule lo decide chi codifica.

Le parole prezzemolo sono le parole di moda che compaiono dappertutto e fanno da addobbo più che da dichiarazione di volontà. Il nome gira già nel parlare comune; qui ne faccio un termine, con una definizione e un elenco. Il fenomeno ne ha avuti molti. Il linguista tedesco Uwe Poerksen nel 1988 le chiamò *Plastikwörter*, parole di plastica: trenta o quaranta parole, uguali in tutte le lingue moderne, come sviluppo, comunicazione, gestione, strategia, sistema. Due anni dopo la linguista Ornella Castellani Pollidori scrisse della «lingua di plastica» dell'italiano. Ivan Illich, riprendendo Poerksen, le chiamava *amoeba words*, parole ameba. Andrea Cornwall e Deborah Eade hanno curato un libro sulle *buzzwords* della cooperazione internazionale (partecipazione, empowerment, sostenibilità, capacity building); nello stesso libro Naomi Alfini e Robert Chambers contano le parole di sei Libri bianchi del governo britannico, dal 1960 al 2006, e con le più frequenti di ciascuno compongono una frase caratteristica: un conteggio e un generatore insieme.

L'esempio di questo libro è la sanità, ma nessuna parola dell'elenco e nessuna delle domande che seguono è propria della sanità.

## Come riconoscerle

Una parola non è prezzemolo da sola: lo è in una frase. Le domande si fanno quindi alla parola dentro il passo in cui compare, e per ognuna «sì» è la risposta che fa sospettare il prezzemolo.

1. **Se la tolgo, la frase dice ancora lo stesso?** Si prova a cancellarla, o a metterci al suo posto «cosa». Se il senso non cambia, la parola faceva da addobbo.
2. **Manca chi fa che cosa, quanto ed entro quando?** Una parola prezzemolo prende il posto della risposta: «rafforzare l'integrazione» non dice chi si incontra con chi, né quante volte.
3. **Starebbe bene, senza cambiare una parola, in un documento su tutt'altro?** Se sì, non dice niente di questo documento.
4. **Sarebbe difficile dichiararsi contrari?** Nessuno è contro la qualità, la partecipazione o la sostenibilità. Una parola su cui tutti sono d'accordo non impegna a niente.
5. **C'era una parola più precisa, che non è stata usata?** Se c'era, la parola prezzemolo ha preso il suo posto.

Le prime tre sono le stesse prove del Generatore; la quarta e la quinta vengono dalle caratteristiche delle parole di plastica descritte da Poerksen. Più sono i sì, più la parola, in quel passo, è prezzemolo.

Per ricordarle tutte insieme basta un'immagine di Illich: una parola di plastica è come un sasso gettato in una conversazione, che fa onde e non colpisce niente.

La stessa parola cambia da un passo all'altro. «Efficacia» è prezzemolo in molte frasi, ma in «interventi di provata efficacia» è un termine tecnico, che rimanda a prove raccolte con un metodo. E a volte la parola prezzemolo perde anche il suo significato. Il piano 2020-2025 scrive «implementare e rafforzare le capacità del sistema pubblico e privato»: ma implementare vuol dire attuare, e le capacità non si attuano, si accrescono. Tolta «implementare», la frase dice ancora lo stesso, «rafforzare le capacità»: è la prima domanda, applicata.

## Contare le parole prezzemolo

Il dizionario delle parole prezzemolo di questo libro ha 35 voci, fra cui «sostenibilità», «governance», «sinergia», «efficientamento», «buone pratiche». L'elenco intero sta nei materiali (cartella `capitolo-7`). Ogni voce ha le sue forme, come il dizionario del capitolo 4: «strategico» si conta anche come «strategica», «strategici», «strategiche»; «stakeholder» anche come «portatori di interesse».

Senza programmare basta una riga nella casella di ricerca dello strumento Parole del Documento di Voyant (in inglese *Document Terms*): le parole separate da virgole, le forme di una stessa parola unite dalla barra verticale (`resilienza|resiliente|resilienti`), le espressioni fra virgolette, con l'apostrofo scritto come uno spazio (`"portatori d interesse"`), perché così Voyant divide le parole. Voyant risponde con una riga per ogni parola in ogni documento. La riga delle 35 parole sta nei materiali, pronta da incollare.

Una trappola nella tabella di Voyant: la colonna Relativa dà le volte per milione di parole, e scrive le migliaia con la virgola all'inglese. «2,699» vuol dire 2.699 volte per milione, cioè 2,7 ogni mille parole; «962» vuol dire 0,96 ogni mille.

Il conteggio insegna due cose che valgono per qualunque dizionario di questo tipo.

**Si legge parola per parola, non con un totale.** Poche parole frequenti possono decidere il risultato da sole. Nel Piano sanitario 1998-2000 «qualità» e «integrazione» fanno più di metà di tutte le parole prezzemolo contate. Un totale che sale o scende direbbe soprattutto che cosa è successo a quelle due.

**Alcune parole crescono per lo schema del documento.** «Equità» passa da 4 volte nel piano 2014-2018 a 230 nel piano 2026-2031. Ma dal 2020 il modello del piano chiede a ogni programma una sezione sull'equità: la crescita viene in buona parte dallo schema, come si è visto nel capitolo 2 per le voci fisse delle schede, e va separata dal resto.

Fatte queste due cautele, si vedono le parole che arrivano. Dieci parole, come governance, empowerment, stakeholder e resilienza, nei tre Piani sanitari dal 1998 al 2008 compaiono 20 volte in tutto; nei Piani della prevenzione sono di casa, e crescono, ogni mille parole, da un piano all'altro. Ogni epoca ha le sue parole di plastica, scrive Poerksen: quelle in voga negli anni Trenta non sono quelle degli anni Novanta. Per vederlo, in qualunque settore, si confrontano documenti vecchi e nuovi dello stesso genere, con la stessa cautela del confronto fra i due generatori: genere ed epoca possono cambiare insieme.

## I due strumenti si correggono

Il Generatore e il dizionario trovano cose diverse, e ciascuno trova ciò che all'altro sfugge. «Particolare attenzione» l'ha trovata il Generatore, perché torna in tutti e tre i piani; nessuno l'avrebbe messa in un elenco di parole di moda. «Roadmap» è nell'elenco, ma nei sei piani compare una volta sola, e il Generatore, che cerca ciò che si ripete, non l'avrebbe mai trovata. Per un lavoro completo si usano tutti e due.

## Il terzo modo

Resta il terzo modo di dire poco, quello che nessuno strumento trova. L'esempio viene dallo sport: l'allenatore di basket che prima della partita dice alla squadra «dobbiamo difendere e fare canestri». Le parole sono concrete, la frase è corretta, nessuno potrebbe obiettare; e non dice niente, perché dice lo scopo al posto del piano. Nei documenti pubblici la frase del coach è quella che dichiara l'obiettivo e si ferma lì: «tutelare e promuovere la salute della popolazione» (piano 2026-2031). In apertura un documento può e deve dirlo; il problema nasce quando la frase prende il posto di ciò che dovrebbe seguirla, chi fa che cosa, con quali mezzi, entro quando. Un generatore non la trova, perché non è una formula; un dizionario non la trova, perché non ha parole di moda. La trova solo chi legge.

È il limite di questo capitolo, e del libro: si contano le parole, non ciò che si fa. Il titolo del libro ha l'ironia di chi pensa che i piani contengano chiacchiere che poi non diventano azioni; e talvolta ha ragione. Il metodo serve a verificare quel «talvolta», senza darlo per scontato: dice dove guardare, e quanto pesa ciò che si trova. Se un piano poi faccia ciò che dice, lo si vede solo uscendo dal testo.

C'è anche un limite interno. La scelta delle formule, come i conteggi del dizionario dei capitoli 4-6, si regge sul giudizio di chi codifica: un Sì o un No, deciso con una regola, ma deciso da una persona. Per questo la regola si scrive prima, e le risposte si conservano: chi non è d'accordo vede su quali espressioni, e può rifare la scelta a modo suo.

## Che cosa tenere

- Dire poco ha tre forme: la formula, la parola prezzemolo, la frase del coach. Le prime due si contano; la terza la trova solo chi legge.
- Un generatore si costruisce in tre passi: le espressioni che tornano in tutti i documenti di un genere, la scelta delle formule con una regola scritta prima, la tavola. Ciò che si aggiunge di proprio si dichiara.
- Per vedere che cosa ha di proprio un genere, si costruisce allo stesso modo il generatore di un altro genere e si confrontano.
- Le espressioni gemelle si rileggono insieme: è il modo più semplice per trovare le proprie sviste.
- Il dizionario delle parole prezzemolo si legge parola per parola; le parole che crescono per lo schema del documento si separano; le parole arrivate si vedono confrontando documenti vecchi e nuovi dello stesso genere.
- Generatore e dizionario si usano insieme: ciascuno trova ciò che all'altro sfugge.

## Per chi usa Python

Nella cartella `capitolo-7` dei materiali ci sono quattro programmi. Il primo ricava dai PDF i testi dei tre Piani sanitari nazionali, togliendo anche le testatine. Il secondo trova le espressioni di due-cinque parole presenti almeno tre volte in ciascun documento e toglie quelle che stanno quasi sempre dentro un'espressione più lunga dello stesso elenco. Il terzo compone frasi a caso dalla tavola di un generatore. Il quarto conta le parole del dizionario delle parole prezzemolo, con le loro forme, in ogni documento, e le riporta ogni mille parole. Le parole si dividono come in Voyant con i Limiti di parola semplici (capitolo 2).

## Fonti

- I. Calvino, «Per ora sommersi dall'antilingua», *Il Giorno*, 3 febbraio 1965; con il titolo «L'antilingua» in *Una pietra sopra*, Einaudi, 1980, e in *Saggi 1945-1985*, a cura di M. Barenghi, Mondadori, 1995.
- G. Orwell, «Politics and the English Language», *Horizon*, 1946.
- M. Marchi e P. Morosini, *Generatore automatico dei piani sanitari*, tavola, primi anni Ottanta; trascritta dalla pagina di Franco Bampi archiviata dalla Wayback Machine il 21 gennaio 2026: <https://web.archive.org/web/20260121120704/https://www.francobampi.it/franco/ditutto/curiosita/generatore_piani_sanitari.htm>
- C.M. Maffei, «Nuovo Piano sanitario nazionale: una cosa seria o una riedizione dei "discorsi del tubo"?», *Epidemiologia & Prevenzione*, blog, 11 giugno 2026.
- U. Poerksen, *Plastikwörter. Die Sprache einer internationalen Diktatur*, Klett-Cotta, 1988; trad. ingl. *Plastic Words. The Tyranny of a Modular Language*, Penn State University Press, 1995.
- O. Castellani Pollidori, «La lingua di plastica», *Studi linguistici italiani*, XVI, 1990, pp. 3-53; *La lingua di plastica. Vezzi e malvezzi dell'italiano contemporaneo*, Morano, 1995.
- D. Cayley, *Ivan Illich in Conversation*, Anansi, 1992, cap. 10.
- A. Cornwall e D. Eade (a cura di), *Deconstructing Development Discourse: Buzzwords and Fuzzwords*, Practical Action e Oxfam, 2010; in particolare N. Alfini e R. Chambers, «Words count».
- Ministero della Sanità, Piano sanitario nazionale 1998-2000; Ministero della Salute, Piani sanitari nazionali 2003-2005, 2006-2008; Piani nazionali della prevenzione 2014-2018, 2020-2025, 2026-2031 (indirizzi nel capitolo 2).

# 8. Adesso tocca a chi legge

*Il percorso in una pagina, i limiti da dichiarare, come rifarlo su altri documenti*

Il libro ha seguito un esempio solo, dall'inizio alla fine: tre Piani nazionali della prevenzione e una domanda sullo spazio che danno alle condizioni di vita e ai comportamenti. L'esempio serviva a provare gli strumenti. Questo capitolo lo mette da parte, e raccoglie quello che resta quando si cambiano i documenti e la domanda: il percorso, i limiti da dichiarare, e qualche indicazione per i documenti che chi legge può avere sottomano.

## Il percorso in una pagina

Ogni passo si può fare senza programmare, cioè con programmi già pronti, che si comandano con il mouse e la tastiera: un browser, un programma di scrittura, un foglio elettronico, Voyant (capitolo 2). Accanto a ogni passo c'è lo strumento che si usa e il capitolo in cui è spiegato.

1. **La domanda, in una frase.** Quanto spazio ha un tema rispetto a un altro, in un documento o in una serie di documenti, e come cambia da un'edizione all'altra. Si scrive prima di aprire i documenti. (Capitoli 1 e 4.)
2. **I documenti.** Si scaricano dalla fonte, se ne conserva una copia, e si annota dove e quando li si è presi. (Capitolo 2.)
3. **Dal documento al testo.** Il PDF si apre in Firefox e il testo si copia in LibreOffice Writer. Si tolgono il frontespizio, l'indice, le testatine, tutto ciò che il documento ripete per impaginarsi; si tiene ciò che ripete perché il suo modello lo chiede. I tagli si scrivono in un file. (Capitolo 2.)
4. **Il primo sguardo.** I testi si caricano in Voyant, con i Limiti di parola semplici. Quante parole, quali tornano più spesso, messe da parte le parole vuote; per confrontare documenti di lunghezza diversa, ogni mille parole. (Capitolo 3.)
5. **Il dizionario.** Prima le definizioni delle categorie, poi le parole. Ogni forma scritta per intero, in tutte le grafie, con la sua regola: si conta, da leggere, si esclude. Scritto prima di contare, e conservato in tutte le sue versioni. (Capitolo 4.)
6. **La lettura nel contesto.** Le forme da leggere si guardano nel riquadro Contesti di Voyant, con trenta-quaranta parole per lato, in un foglio elettronico ordinato perché le frasi simili stiano vicine. Le decisioni si prendono per gruppi e diventano regole, ciascuna con la sua ragione. Anche le forme sicure si controllano su un campione. Dopo qualche settimana si rileggono alcune righe già decise: dove si cambia idea, la regola va scritta meglio. (Capitolo 5.)
7. **Il conteggio.** Il dizionario si chiede a Voyant con due collegamenti, preparati da una pagina dei materiali; il foglio elettronico toglie a ogni forma le volte in cui sta dentro una forma più lunga. Si leggono i risultati solo quando i controlli del foglio danno tutti OK. (Capitolo 6.)
8. **Il modo di dire.** Le formule che il genere di documento ripete si trovano con lo strumento Sintagmi di Voyant e un foglio elettronico; le parole di moda, con il dizionario delle parole prezzemolo. (Capitolo 7.)

## I limiti da dichiarare sempre

Ogni lavoro ha i suoi limiti, e l'esempio del libro ne ha mostrati parecchi. Tre però valgono per qualunque documento, e vanno scritti sempre, accanto ai risultati.

**Si contano le parole, non quello che si fa.** Un piano che nomina cento volte la casa non ha costruito una casa. Il conteggio dice quanto spazio un tema occupa nel testo; se poi il documento si traduca in azioni concrete, lo si vede solo uscendo dal testo. Il titolo del libro, *A parole*, lo dichiara. E c'è un modo di dire poco che nessuno strumento trova: la frase del coach del capitolo 7, fatta di parole concrete, che dice lo scopo al posto del piano. La trova solo chi legge.

**Le parole prezzemolo non le decide nessuna regola.** Quando una parola sta in un elenco di parole di moda («equità, resilienza e sostenibilità»), non dice niente di preciso, e nessuna regola sulle parole vicine può stabilire se parli del tema che si conta. Neppure chi legge sa decidere con sicurezza: rileggendo la stessa riga una seconda volta, può dare la risposta opposta. Nell'esempio quei casi sono stati lasciati fuori dal conteggio, e dichiarati (capitolo 5).

**Il dizionario è una scelta di chi lo scrive.** Con l'ambiente fra i prerequisiti, i piani dell'esempio parlano più di condizioni di vita che di comportamenti; senza l'ambiente, parlano molto più di comportamenti (capitolo 6). Le due frasi sono vere tutte e due, ciascuna con il suo dizionario. Le categorie aggiunte, tolte o allargate si dichiarano una per una, perché chi legge possa rifare il conto con le scelte sue. Un modello linguistico, come quelli delle finestre di chat, non cambia le cose: se gli si fanno leggere le righe, dà un'altra lettura, da dichiarare come le altre, non un giudizio neutrale.

Ai tre limiti l'esempio ne ha aggiunti altri, che si dichiarano quando ci sono: il conteggio misura anche lo schema del documento, come l'equità che i piani recenti mettono in ogni scheda (capitolo 6); quando i documenti confrontati sono di genere diverso e di epoche diverse, non si sa quanto della differenza dipenda dall'uno e quanto dall'altra (capitolo 7).

## Come rifarlo su altri documenti

Il percorso è lo stesso per qualunque documento scritto. Cambiano la domanda, il dizionario, e qualche accorgimento che dipende dal genere di documento. Quattro esempi.

### Il piano della prevenzione della propria regione

L'Intesa fra Stato e Regioni che approva il Piano nazionale della prevenzione 2026-2031 chiede alle Regioni di adottare, entro il 31 dicembre 2026, il proprio piano regionale. È il caso più vicino all'esempio del libro: il dizionario dei capitoli 4-6 si usa quasi senza cambiarlo, e la domanda può essere se il piano della prevenzione della propria regione dia alle condizioni di vita lo stesso spazio del piano nazionale, o un altro; oppure come lo diano due regioni vicine.

L'accorgimento riguarda lo schema. I piani regionali seguono un modello fissato a livello nazionale, con le stesse schede e le stesse voci; il conteggio misurerà anche quel modello. Il confronto regge fra documenti costruiti sullo stesso schema, e le voci fisse, come l'equità che ogni scheda deve avere, si guardano a parte.

### Il programma elettorale del proprio comune

È il caso del 2003, raccontato nel capitolo 1: i programmi delle liste che si presentano alle stesse elezioni. La domanda si sceglie: quanto spazio danno ai giovani e quanto agli anziani, al trasporto pubblico e all'automobile, alle frazioni e al capoluogo. Il dizionario si scrive da quella domanda, con le sue definizioni.

L'accorgimento riguarda la lunghezza. Il programma di una lista per un comune piccolo può avere poche migliaia di parole. In un testo di tremila parole una sola occorrenza in più sposta il conto di 0,33 ogni mille: i numeri piccoli vanno letti con le volte accanto, non solo ogni mille parole. Le occorrenze da leggere, poi, sono poche, e si leggono tutte, senza campione. Per costruire un generatore come quello del capitolo 7 servono almeno tre documenti dello stesso genere: i programmi della stessa lista in tre elezioni, per esempio.

### I verbali di un consiglio

I verbali di un consiglio comunale, o di un altro organo pubblico, si raccolgono per anni, e permettono di vedere un tema che entra, cresce o sparisce. Un documento per anno, e la domanda è sul tempo: in quale anno compare una parola, quando diventa frequente. È lo stesso modo in cui il capitolo 7 ha visto le parole arrivate nei piani.

L'accorgimento riguarda chi scrive. Un verbale è spesso un riassunto, scritto da chi verbalizza: le parole contate sono anche le sue, oltre che quelle di chi ha parlato. Se cambia chi verbalizza, può cambiare il lessico senza che cambi il consiglio. Si annota quindi, quando lo si sa, chi ha scritto ogni verbale.

### I propri scritti

Il metodo si può rivolgere anche a sé stessi: le proprie lettere, gli articoli, le relazioni di lavoro scritte in anni diversi. Le parole più frequenti, quelle arrivate a un certo punto, le formule che si ripetono senza accorgersene. Le cinque domande del capitolo 7 per riconoscere le parole prezzemolo, applicate ai propri testi, sono un buon esercizio.

L'accorgimento riguarda la riservatezza. I propri scritti non sono documenti pubblici: conviene lavorarli con Voyant Server, che gira sul proprio computer, e non con il sito di Voyant, dove i testi caricati finiscono sul server di Voyant (capitolo 2).

### Il dizionario delle parole prezzemolo

Dei due dizionari del libro, quello delle categorie è legato alla domanda dell'esempio, e per un'altra domanda si riscrive. Quello delle parole prezzemolo no: nessuna delle sue 35 parole è propria della sanità, e nessuna delle cinque domande per riconoscerle. Si usa così com'è su un programma elettorale, su un bilancio sociale, sui verbali di un consiglio. Sta nei materiali, con le sue forme e la riga pronta da incollare in Voyant (capitolo 7). Chi lo usa su documenti di un altro settore troverà parole di moda che l'elenco non ha, e le può aggiungere, dichiarandole.

## L'ultima pagina

I conti del 2003 si sono potuti rifare solo in parte, ventitré anni dopo, perché l'articolo nominava le parole traccianti senza dire quali forme aveva contato. Quell'articolo chiudeva dicendo che il gioco si fermava lì, perché andando oltre avrebbe potuto diventare troppo importante. Questo libro è andato oltre, con le regole che servono perché il gioco diventi un lavoro che altri possono controllare. Il resto lo fa chi legge, con i documenti e le domande che gli interessano.

## Per chi usa Python

I programmi dei capitoli dal 2 al 7 si usano nello stesso ordine del percorso. Il LEGGIMI principale dei materiali li elenca, con la cartella di ciascuno; il LEGGIMI della cartella dice quali file ogni programma legge e scrive.

## Fonti

- Ministero della Salute, Piano nazionale della prevenzione 2026-2031; intesa della Conferenza Stato-Regioni n. 69/CSR del 21 maggio 2026.

# Glossario

*Le parole tecniche del libro, spiegate come nel testo, con il capitolo in cui compaiono per la prima volta o sono spiegate per esteso*

Ogni voce dà il significato con cui la parola è usata in questo libro. Altri libri, e altre discipline, possono usarla in un senso più largo o diverso: chi la incontra altrove ne tenga conto.

**Accavallamento.** Due forme del dizionario si accavallano quando hanno un pezzo in comune senza che una contenga l'altra, come «politiche di sostenibilità» e «sostenibilità ambientale». Dove compaiono insieme («politiche di sostenibilità ambientale»), il foglio elettronico conterebbe la stessa occorrenza due volte. Il rimedio è aggiungere al dizionario l'espressione intera, che contiene le altre due; il controllo si ripete a ogni versione del dizionario. *Capitolo 4.*

**Analisi del contenuto.** Lo studio di un insieme di testi fatto con regole scritte prima: si decide che cosa cercare, lo si cerca allo stesso modo in tutti i testi, e si conta quanto spazio occupa, in modo che altri possano rifare il lavoro. È l'argomento di tutto il libro. *Capitolo 1.*

**Antilingua.** Il nome che Italo Calvino, in un articolo del 1965, diede all'italiano di chi «non sa dire ho "fatto", ma deve dire "ho effettuato"»: una lingua che serve a mostrare che la propria funzione sta più in alto delle cose dette. *Capitolo 7.*

**Bozza.** Ognuna delle versioni del dizionario delle categorie, nata da un passaggio del lavoro e conservata con la sua data. Il dizionario di questo libro ne ha avute sette; i conteggi usano la settima, con 377 forme. *Capitolo 4.*

**Campione.** Una parte delle occorrenze, presa per controllare le altre senza leggerle tutte. Si sceglie in modo che chi legge non prenda, senza volerlo, i passi più chiari o quelli che ricorda meglio: a caso, oppure una riga ogni dieci. *Capitolo 5.*

**Carta di Ottawa.** Il documento sulla promozione della salute approvato nel 1986 dalla prima Conferenza internazionale sul tema. Elenca le «condizioni e risorse fondamentali della salute», che il libro chiama prerequisiti della salute. *Capitoli 1 e 4.*

***Citizen sociology*.** La sociologia fatta dai cittadini, come la intende questa collana: il cittadino fa da sé tutto il percorso, dalla domanda al numero, con i documenti che le istituzioni pubblicano e con strumenti gratuiti. Nella *citizen science* e nella *citizen social science*, invece, i cittadini raccolgono i dati, e il progetto resta dei ricercatori. *Capitolo 1.*

**Codificare.** Vuol dire dare a un pezzo di testo una risposta scelta da un elenco fissato prima: una categoria, oppure un Sì o un No a una domanda, come «è una formula?». *Capitolo 7.*

**Collegamento.** Un indirizzo da aprire nel browser che porta a Voyant una domanda già scritta: quale corpus contare (il codice che Voyant gli assegna al caricamento), con quale strumento (Parole del Documento) e quali forme. Aperto, Voyant risponde con una pagina di solo testo, una riga per ogni forma trovata in ogni documento, da copiare in un foglio elettronico. Serve quando il dizionario è troppo lungo per la casella di ricerca; i collegamenti li prepara una pagina dei materiali. *Capitolo 6.*

**Concordanza.** L'elenco di tutte le volte in cui una parola compare in un testo, ognuna con le parole che la precedono e quelle che la seguono, allineate in modo che la parola cercata stia sempre al centro. La prima fu compilata a Parigi verso il 1230, sulla Bibbia latina. In Voyant è il riquadro Contesti. *Capitolo 5.*

**Corpus.** L'insieme dei testi su cui si lavora. È la parola della linguistica, e Voyant la usa per l'insieme dei testi caricati insieme: a ogni corpus Voyant assegna un codice, che compare nell'indirizzo della pagina (capitolo 6). *Capitolo 3.*

**Densità del vocabolario.** Le parole diverse divise per le parole totali. Scende da sola quando un testo si allunga, perché le parole già usate tornano: si confronta solo fra testi di lunghezza simile. *Capitolo 3.*

**Determinanti della salute.** Vedi *Prerequisiti della salute*.

**Denominatore.** Vedi *Ogni mille parole*.

**Dizionario delle categorie.** Un elenco di categorie, ognuna con le parole che la rappresentano, scritte forma per forma, ciascuna con la sua regola. Si scrive a partire da una domanda e da definizioni, prima di contare, e si conserva intero. È lo strumento più vecchio dell'analisi del contenuto fatta con il computer. *Capitolo 4.*

**Dizionario delle parole prezzemolo.** L'elenco, con le loro forme, di 35 parole di moda che si contano per misurare quanto un documento ne usa. Nessuna è propria della sanità. *Capitolo 7.*

**Estensione.** La parte del nome di un file che sta dopo il punto, e che dice ai programmi che cosa il file contiene: `.txt` un testo qualunque, `.tsv` una tabella con le colonne separate da tabulazioni, `.csv` una tabella con le colonne separate da virgole o da punti e virgola. *Capitolo 5.*

**Famiglie P e S.** Le due famiglie di categorie del dizionario dell'esempio: P, i prerequisiti della salute della Carta di Ottawa, più il lavoro e l'ambiente di vita; S, gli stili di vita, cioè fumo, alcol, alimentazione, attività fisica e dipendenze. P0 e S0 raccolgono le parole che nominano la famiglia in generale. *Capitolo 4.*

**Forma.** Una parola così come è scritta: «piano» e «piani» sono due forme, «promuovere» e «promuove» altre due. Il libro conta le forme, e il dizionario le scrive tutte per intero. Vedi anche *Lemma*. *Capitolo 3.*

**Formula.** Un'espressione fatta, che suona seria, non dice chi deve fare che cosa e si può spostare senza cambiarla in un documento su tutt'altro argomento: «particolare attenzione», «buone pratiche», «presa in carico» usata senza dire che cosa si farà. Si trovano con un generatore. *Capitolo 7.*

**Frase del coach.** Una frase fatta di parole concrete, senza formule e senza parole di moda, che non dice niente lo stesso perché dice lo scopo al posto del piano: «dobbiamo difendere e fare canestri». Nessuno strumento la trova; la trova solo chi legge. *Capitolo 7.*

**Generatore.** Una tavola a colonne di espressioni ripetute di un genere di documenti, da cui si compongono frasi che suonano come quei documenti e non dicono niente. Il primo fu il *Generatore automatico dei piani sanitari* di Marco Marchi e Piero Morosini, nei primi anni Ottanta. Il libro ne costruisce uno di oggi in tre passi: le espressioni che tornano in tutti i documenti, la scelta delle formule con una regola scritta, la tavola. *Capitolo 7.*

**Lemma.** La forma che si cerca nel vocabolario e che raccoglie le altre: «piano» per il singolare e il plurale, «promuovere» per tutte le forme del verbo. Voyant non riconduce le forme al lemma. *Capitolo 3.*

**Lettura per gruppi.** Il modo di leggere una concordanza ordinando le righe secondo le parole che seguono la parola cercata: le righe che si ripetono («ambiente e salute», «ambienti di vita») si mettono vicine, e la decisione si prende una volta per tutto il gruppo. *Capitolo 5.*

***Lifestyle drift*.** La deriva verso gli stili di vita: la tendenza delle politiche a partire riconoscendo che bisogna agire sulle condizioni sociali ed economiche da cui nascono le disuguaglianze di salute, per poi scivolare verso i comportamenti individuali. La descrivono così Jennie Popay, Margaret Whitehead e David Hunter in un editoriale del 2010. *Capitolo 4.*

**Limiti di parola semplici.** L'impostazione di Voyant (in inglese *Simple Word Boundaries*) che divide il testo in parole secondo la definizione del libro: una sequenza di lettere. Va scelta prima di caricare i testi. *Capitolo 2.*

**Modello linguistico.** Il programma che sta dietro le finestre di chat come ChatGPT e Gemini: ha imparato da un'enorme quantità di testi a continuare un discorso, e sa rispondere a una domanda su un passo. Se gli si fanno leggere le righe di un documento, dà un'altra lettura, da dichiarare come le altre. *Capitolo 8.*

**Netto.** Le volte in cui una forma del dizionario compare da sola, e non dentro un'espressione più lunga del dizionario: a «ambienti», trovata 106 volte, si tolgono le 47 in cui sta dentro «ambienti di vita» e simili, e il netto è 59. *Capitolo 6.*

**Occorrenza.** Ogni volta che una parola compare in un testo. «Sostenibilità» ha 89 occorrenze nei tre piani: è la stessa parola, comparsa 89 volte. *Capitolo 2.*

**Ogni mille parole.** Il modo di contare che permette di confrontare documenti di lunghezza diversa: le volte di una parola divise per tutte le parole del documento, moltiplicate per mille. Il numero per cui si divide, il **denominatore**, dice rispetto a che cosa si conta: qui tutte le parole del documento. Lo stesso conteggio, diviso per le sole parole piene o per le parole senza le parole vuote, dà un altro numero; per questo il denominatore si dichiara sempre. In Voyant la colonna Relativa dà invece le volte ogni milione di parole, con le migliaia scritte all'inglese: «9,546» vuol dire 9,5 ogni mille. *Capitolo 3.*

**Parola.** Per questo libro, una sequenza di lettere: l'apostrofo, il trattino, le cifre e ogni altro segno la interrompono. «Dell'aria» sono quindi due parole, «dell» e «aria». *Capitolo 2.*

**Parole arrivate.** Fra le parole prezzemolo, quelle che compaiono a un certo punto e crescono da un documento all'altro: nei piani dell'esempio «governance», «empowerment», «stakeholder». Si vedono confrontando documenti vecchi e nuovi dello stesso genere. *Capitolo 7.*

**Parole piene.** I sostantivi, gli aggettivi e i verbi: le parole che portano significato. Nel 2003 le frequenze erano calcolate sulle sole parole piene. *Capitoli 1 e 3.*

**Parole prezzemolo.** Le parole di moda che stanno bene dappertutto, «come il prezzemolo», e costituiscono una forma di addobbo anziché di impegno: «sinergia», «governance», «resilienza». Cinque domande aiutano a riconoscerle in un passo. Hanno avuto molti nomi: parole di plastica (Uwe Poerksen, Ornella Castellani Pollidori), parole ameba (Ivan Illich), *buzzwords*. *Capitoli 5 e 7.*

**Parole traccianti.** Il nome che nell'articolo del 2003 avevamo dato alle parole scelte per rappresentare ogni tema: un piccolo dizionario delle categorie. *Capitolo 1.*

**Parole vuote.** Gli articoli, le preposizioni, le congiunzioni, i pronomi, le forme più comuni di «essere» e «avere»: le parole più frequenti di qualunque testo, che tengono insieme la frase ma non dicono di che cosa parla. Si mettono da parte con una **lista di parole vuote**, che si dichiara e, se la si cambia, si registra. *Capitolo 3.*

**Prerequisiti della salute.** Le «condizioni e risorse fondamentali della salute» della Carta di Ottawa: la pace, la casa, l'istruzione, il cibo, il reddito, un eco-sistema stabile, la continuità delle risorse, la giustizia e l'equità sociale. Sono la famiglia P del dizionario dell'esempio. In molti testi si chiamano **determinanti della salute**, e quelli sociali ed economici determinanti sociali. *Capitoli 1 e 4.*

**Python.** Un linguaggio di programmazione: con un programma scritto in Python si danno al computer istruzioni scritte, e lui ripete tutti i passi da solo. È la seconda strada del libro, riassunta in fondo a ogni capitolo per chi sa già programmare. *Capitolo 2.*

**Regola** (di una forma). Che cosa fare di una forma del dizionario quando la si trova: **si conta**, se in quei documenti ha un significato solo; **da leggere**, se ne ha più d'uno e si decide guardando le frasi; **si esclude**, se è un'espressione che contiene una parola della categoria ma parla d'altro. Vedi anche *Trappola*. *Capitolo 4.*

**Regola rovesciata.** Il passaggio da «si conta, salvo eccezioni» a «si conta solo in certe espressioni», quando una parola è usata in tanti sensi diversi, o in nessun senso preciso. Nell'esempio è successo a «sostenibilità». *Capitolo 5.*

**Riga di ricerca.** Più parole scritte in una riga sola, da incollare nella casella di ricerca dello strumento Parole del Documento di Voyant: le parole separate da virgole, le forme di una stessa parola unite dalla barra verticale, le espressioni di più parole fra virgolette, con l'apostrofo scritto come uno spazio. *Capitolo 7.*

**Senza programmare.** La strada principale del libro: ogni passo si fa con programmi già pronti, che si comandano con il mouse e la tastiera (un browser, un programma di scrittura, un foglio elettronico, Voyant). *Capitolo 2.*

**Server.** Un servizio a cui altri programmi mandano domande e da cui ricevono risposte. Voyant Server è Voyant che funziona come server sul proprio computer. *Capitolo 2.*

**Solo testo.** Un file che contiene le lettere e gli a capo, e nient'altro: niente caratteri tipografici, grassetti o impaginazione. Ha di solito l'estensione `.txt`, ed è il formato che Voyant legge senza sorprese. *Capitolo 2.*

**Testatina.** La riga che un documento ripete in cima o in fondo a ogni pagina, di solito il titolo. Estratta con il testo, compare una volta per pagina e altera i conteggi; si toglie. *Capitolo 2.*

**Trappola.** Un'espressione che contiene una parola della categoria ma parla d'altro («casa di riposo», «case della comunità»). Si scrive nel dizionario con la regola «si esclude», perché chi rifà il conto sappia che cosa è stato tolto. *Capitolo 4.*

**Voyant Tools.** Un ambiente gratuito per leggere e analizzare testi, nato in Canada dal lavoro di Stéfan Sinclair e Geoffrey Rockwell e tradotto in italiano dall'AIUCD. Si usa dal browser, senza installare niente, e mostra i testi in riquadri: il Sommario, i Termini e la nuvola di parole (Cirrus), gli Andamenti, le Parole del Documento, i Contesti, i Sintagmi. **Voyant Server** è la versione da installare sul proprio computer, con Java 11: funziona senza rete, e i testi non escono dal computer. *Capitolo 2.*
