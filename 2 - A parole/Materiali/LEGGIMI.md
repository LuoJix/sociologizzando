# A parole: i materiali

Questa raccolta accompagna il libro *A parole. Contare e leggere le parole dei documenti pubblici con strumenti gratuiti*, secondo volume della collana Sociologizzando. Contiene i fogli elettronici, le pagine, gli elenchi e i programmi che servono per rifare il lavoro del libro, sui tre Piani nazionali della prevenzione dell'esempio o su documenti propri.

Non serve saper programmare. Tutto il libro si rifà con un browser, Voyant Tools e un foglio elettronico; i programmi in Python sono una seconda strada, per chi programma.

## Che cosa c'è

Una cartella per ogni capitolo che ha del lavoro da rifare, dal 2 al 7. Ogni cartella ha un suo `LEGGIMI.md`, con le istruzioni e i dettagli che il capitolo lascia fuori.

| Cartella | Che cosa contiene |
| --- | --- |
| `capitolo-2` | gli indirizzi dei tre piani, il file dei tagli, come installare Voyant sul proprio computer, il programma che ricava i testi dai PDF |
| `capitolo-3` | la lista di parole vuote di Voyant, il programma che conta le parole più usate |
| `capitolo-4` | il dizionario delle categorie del libro e tutte le sue bozze, il programma che controlla un dizionario |
| `capitolo-5` | le decisioni sulle parole a doppio senso, il foglio dell'esempio di «sostenibilità», il programma che prepara le concordanze |
| `capitolo-6` | la pagina che prepara i collegamenti a Voyant, il foglio che conta il dizionario, il programma che fa lo stesso conteggio |
| `capitolo-7` | la pagina e il foglio delle espressioni ripetute, le espressioni con le mie risposte, la tavola del Generatore, le parole prezzemolo, quattro programmi |

Il capitolo 1 e il capitolo 8 non hanno conti da rifare, e non hanno una cartella.

I documenti analizzati non ci sono, né in PDF né come testo: sono del Ministero della Salute, che li pubblica. Nei LEGGIMI dei capitoli 2 e 7 ci sono gli indirizzi da cui scaricarli, e il libro insegna a ricavarne i testi.

## Che cosa serve

- **Un browser**, per Voyant Tools (<https://voyant-tools.org>), gratuito e senza registrazione, e per le pagine `Prepara i collegamenti.html`, che si aprono nel browser con un doppio clic.
- **Un foglio elettronico.** Le istruzioni del libro sono scritte per LibreOffice Calc, gratuito (<https://it.libreoffice.org>). I fogli si aprono anche con Excel e con Numbers.
- **Voyant Server**, se si preferisce non mandare i testi in rete o se il sito non risponde: è Voyant installato sul proprio computer. I passi sono nel LEGGIMI di `capitolo-2`.
- **Per chi programma, Python 3**, senza pacchetti aggiuntivi. Per ricavare i testi dai PDF serve anche `pdftotext`, che si installa come dice il LEGGIMI di `capitolo-2`.

## In che ordine

Le cartelle seguono il libro, e conviene usarle nello stesso ordine: ogni capitolo lavora su ciò che ha preparato il precedente. Con Voyant si lavora sempre sui tre testi caricati come nel capitolo 2; solo il confronto del capitolo 7 aggiunge un secondo corpus, con i tre Piani sanitari nazionali. Con Python, il programma di `capitolo-2` scrive i tre testi nella cartella `capitolo-2/testi`, e i programmi dei capitoli successivi li leggono da lì.

## Scaricare i materiali

Da Zenodo, l'archivio pubblico che conserva i materiali in modo permanente: nella pagina del deposito, <https://doi.org/10.5281/zenodo.24371812>, si scarica il file `.zip`. Un doppio clic lo apre e crea una cartella con tutto il contenuto. È l'indirizzo stampato nel libro, nella pagina «I materiali», e porta sempre alla versione più recente.

Da GitHub: nella pagina della raccolta, <https://github.com/LuoJix/sociologizzando>, si fa clic sul pulsante verde **Code** e poi su **Download ZIP**, e si apre il file `.zip` allo stesso modo.

La raccolta è di tutta la collana Sociologizzando, e contiene anche i materiali degli altri volumi: quelli di questo libro stanno nella cartella `2 - A parole`, sotto `Materiali`. Conviene spostare la cartella in un posto facile da ritrovare, per esempio in Documenti, lasciando le cartelle dei capitoli una accanto all'altra: i programmi di un capitolo leggono i file preparati nei capitoli precedenti.

## Per chi usa Python

I programmi si lanciano dal Terminale (sul Mac e su Linux) o dal Prompt dei comandi (su Windows), stando nella cartella del programma: `python3 nome_del_programma.py`. Su Windows il comando può essere `python` o `py` invece di `python3`.

Ogni programma scrive i suoi file nella propria cartella, accanto a sé. Il LEGGIMI di ogni capitolo dice che cosa il programma deve stampare: se il risultato è lo stesso, i testi e il programma sono quelli del libro. Con documenti propri i numeri saranno diversi, ed è normale.

## Licenze

- **Testi** (questi `LEGGIMI.md` e gli altri file `.md`) e **file scritti per il libro** (il file dei tagli, il dizionario e le sue bozze, le espressioni con le mie risposte, la tavola del Generatore, le parole prezzemolo): licenza Creative Commons BY-NC-SA 4.0 (<https://creativecommons.org/licenses/by-nc-sa/4.0/deed.it>), come il libro: si possono copiare e adattare citando l'autore, senza scopo di lucro e condividendo allo stesso modo.
- **Programmi, pagine e fogli elettronici** (i file `.py`, `.html` e `.xlsx`): licenza MIT, nel file `LICENSE-CODE`. Si possono usare, cambiare e ridistribuire liberamente, anche per lavoro, conservando l'indicazione dell'autore.
- **La lista di parole vuote** `capitolo-3/stop.it.txt` viene da Voyant Tools ed è distribuita con la licenza di Voyant, la GNU GPL 3 (<https://www.gnu.org/licenses/gpl-3.0.html>).
- **I documenti analizzati** non sono inclusi. Le brevi righe dei piani che compaiono negli esempi (per esempio nel foglio di «sostenibilità» del capitolo 5) sono citate a scopo di studio, e restano dei loro autori.
