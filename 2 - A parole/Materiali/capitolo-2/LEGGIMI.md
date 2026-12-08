# Capitolo 2: dal documento al testo

Questa cartella serve a rifare il primo passo del libro: dai tre Piani nazionali della prevenzione, in PDF, ai tre file di testo su cui si conta.

Contiene:

- `tagli.csv`, il file dei tagli: che cosa si toglie da ogni piano prima di contare;
- `estrai_testo.py`, un programma in Python che fa da solo tutti i passi del capitolo, per chi programma;
- questo LEGGIMI, che dice anche come installare Voyant sul proprio computer.

I piani non ci sono, né in PDF né come testo: si scaricano dal sito del Ministero della Salute, che li pubblica. I testi su cui si conta sono copie modificate (senza frontespizio e indice) di documenti altrui, e non li distribuisco; il capitolo e il programma insegnano a ricavarli. Gli indirizzi sono qui sotto.

## I tre piani

| Piano | Pagine | Indirizzo |
|---|---:|---|
| 2014-2018 | 88 | <https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_2285_allegato.pdf> |
| 2020-2025 | 216 | <https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_2955_allegato.pdf> |
| 2026-2031 | 249 | <https://www.salute.gov.it/new/sites/default/files/2026-05/piano%20nazionale%20prevenzione.pdf> |

Indirizzi controllati il 25 novembre 2026. Se uno non funziona più, si cerca il titolo del piano sul sito del Ministero: i documenti pubblici si spostano, anche quando sono atti ufficiali. Quando ho cominciato il lavoro, all'indirizzo del piano 2014-2018 c'era una pagina d'errore, e ho dovuto prendere copie da altri siti; pochi giorni dopo il piano 2014-2018 era di nuovo sul sito del Ministero, e tutti e tre i piani stavano a indirizzi nuovi. Ho confrontato le copie con quelle ufficiali, e il testo era lo stesso, parola per parola.

Ne vengono tre regole, che valgono per qualunque documento:

1. si conserva una copia del file che si è usato, perché fra un anno potrebbe non esserci più, o esserci in una versione diversa;
2. si annota dove e quando lo si è preso, in un file di testo accanto ai documenti;
3. se si è usata una copia trovata su un altro sito, appena possibile la si confronta con quella ufficiale.

## Il file dei tagli

`tagli.csv` si apre con qualunque foglio elettronico (in LibreOffice, come separatore, il punto e virgola). Ha una riga per ogni taglio:

| Piano | Il taglio comincia con | e finisce prima di | Che cosa si toglie |
|---|---|---|---|
| 2014-2018 | (inizio del testo) | 1. Introduzione | il frontespizio e l'indice del piano |
| 2020-2025 | (inizio del testo) | Sintesi | il frontespizio e l'indice del piano |
| 2026-2031 | (inizio del testo) | 1. Introduzione | il frontespizio e l'indice del piano |
| 2026-2031 | Sommario | Finalità e criteri ispiratori | l'indice dell'allegato sull'equità |

«(inizio del testo)» vuol dire dalla prima riga: il frontespizio sta prima dell'indice, e si toglie insieme. La riga dove il taglio finisce è quella **senza** puntini e numero di pagina: dentro l'indice c'è anche una riga «1. Introduzione», ma è seguita da una fila di puntini; quella giusta è seguita dal testo vero.

## Voyant sul proprio computer: Voyant Server

Il sito voyant-tools.org a volte non risponde, e i testi caricati finiscono sul server di Voyant. Voyant si può installare sul proprio computer: si chiama **Voyant Server**, è gratuito come il sito, funziona senza rete e i testi non escono dal computer. Sugli stessi testi dà gli stessi numeri del sito. Per il libro ho usato la versione 2.6.26.

Si installa in tre passi.

1. **Java nella versione 11.** È il programma che serve a far funzionare Voyant Server. Si scarica gratis da <https://adoptium.net>, scegliendo la versione 11 (in inglese *Temurin 11*) per il proprio sistema, e si installa come un programma qualunque. Deve essere proprio la 11: con una versione più recente Voyant Server si avvia, ma non risponde.
2. **Voyant Server.** Si scarica il file `VoyantServer.zip` dalla pagina del progetto, <https://github.com/voyanttools/VoyantServer>, alla voce *Releases*: circa mezzo gigabyte. Lo si estrae in una cartella.
3. **L'avvio.** Nella cartella si fa doppio clic su `VoyantServer.jar`.

Si apre una piccola finestra, *Voyant Server*, e dopo qualche secondo il browser, con la solita pagina iniziale di Voyant a un indirizzo che comincia con `127.0.0.1:8888`: vuol dire «questo computer». Da lì Voyant si usa come sul sito.

- La finestra a volte si apre dietro le altre. Conviene cercarla prima di fare un secondo doppio clic, che avvierebbe un'altra copia del programma.
- Per spegnere Voyant si preme **Stop Server** nella finestra, e poi la si chiude.

**Se sul computer c'è già un'altra versione di Java**, il doppio clic usa quella, e Voyant Server non risponde. Allora lo si avvia dal Terminale (sul Mac e su Linux) o dal Prompt dei comandi (su Windows), dalla cartella di Voyant Server, indicando la Java 11. Sul Mac il comando è:

```
"$(/usr/libexec/java_home -v 11)/bin/java" -jar VoyantServer.jar
```

Su Windows e su Linux al posto della prima parte si scrive il percorso del file `java` dentro la cartella della Java 11 installata, per esempio `"C:\Program Files\Eclipse Adoptium\jdk-11…\bin\java.exe" -jar VoyantServer.jar`.

## Per chi usa Python

`estrai_testo.py` fa da solo i passi del capitolo:

1. estrae il testo dai PDF con `pdftotext`;
2. riattacca le parole spezzate a fine riga con il trattino;
3. toglie le parti elencate in `tagli.csv`;
4. toglie gli indirizzi web;
5. scrive i tre file di testo nella cartella `testi/` e dice quante parole ha ciascuno.

Le parole si contano come in Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere, e apostrofi, trattini e cifre la interrompono.

**Che cosa serve.** Python 3, senza pacchetti aggiuntivi, e `pdftotext`, che fa parte di **Poppler**, una raccolta gratuita di programmi per i PDF (<https://poppler.freedesktop.org>). Si installa così:

- sul Mac, con Homebrew: `brew install poppler`;
- su Linux (Debian, Ubuntu): `sudo apt install poppler-utils`;
- su Windows, con conda: `conda install -c conda-forge poppler`.

**Come si usa.**

1. Si crea, accanto al programma, una cartella `pdf`.
2. Ci si mettono i tre piani scaricati, con questi nomi: `PNP_2014-2018.pdf`, `PNP_2020-2025.pdf`, `PNP_2026-2031.pdf`.
3. Dalla cartella del programma: `python3 estrai_testo.py`.

Si deve vedere:

```
PNP_2014-2018: 45478 parole; tolte 224 con i tagli e 16 indirizzi web
PNP_2020-2025: 107391 parole; tolte 233 con i tagli e 41 indirizzi web
PNP_2026-2031: 84552 parole; tolte 426 con i tagli e 56 indirizzi web
```

### Perché il programma trova meno parole della copia a mano

Copiando il testo dal PDF aperto nel browser, come nel capitolo, i tre piani hanno circa 45.600, 107.800 e 85.200 parole: da 120 a 660 parole in più di `pdftotext`, meno dell'uno per cento. Le ragioni sono tre.

- **Gli indirizzi web.** Il programma li toglie, la copia a mano li lascia (il capitolo spiega perché si possono lasciare). Voyant spezza un indirizzo in parole: «www», «salute», «gov», «it».
- **Le parole spezzate a fine riga con il trattino.** `pdftotext` le riattacca togliendo il trattino, e così «socio-economica» diventa «socioeconomica». La copia dal browser tiene il trattino, e ha ragione.
- **Le tabelle.** A volte `pdftotext` attacca il contenuto di due celle vicine, e nascono parole che non esistono, come «istatindagine»: la sigla ISTAT in una cella, la parola «Indagine» in quella accanto.

Nelle categorie contate nel capitolo 6 le differenze si riducono a poche occorrenze per piano, al massimo tre. Nessun risultato cambia; ma chi rifà i conti con un altro strumento trova un numero un po' diverso, e deve poter sapere perché. Per questo, insieme ai tagli, si dichiara lo strumento con cui si è estratto il testo.

### Che cosa vuol dire «parola»: l'esempio del 2003

Il capitolo 1 racconta l'analisi dei programmi elettorali trentini del 2003. L'articolo dava, per il programma del centrosinistra, 59.217 parole. Rifacendo il conto sullo stesso PDF si ottengono due numeri diversi, a seconda di come si conta:

- contando i pezzi di testo separati da uno spazio, il modo dei programmi più comuni, le parole sono **58.940**;
- contando le sequenze di lettere, come in questo libro, sono **59.214**, tre in meno dell'articolo.

La differenza viene da due casi che i due modi trattano all'opposto. «Dell'ambiente» fra due spazi è un pezzo solo; come sequenze di lettere sono due parole, «dell» e «ambiente». Le cifre e i segni isolati («2003», «%») contando gli spazi valgono una parola ciascuno, contando le lettere nessuna. I due effetti vanno in direzioni opposte e quasi si compensano: per questo i totali sono vicini, ma le parole contate non sono le stesse.
