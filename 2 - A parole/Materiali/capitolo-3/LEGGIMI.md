# Capitolo 3: le parole più usate

Questa cartella serve a rifare i conti del capitolo 3: quante parole ha ogni piano, quante parole diverse, quali tornano più spesso, e quante volte ogni mille parole.

Contiene:

- `stop.it.txt`, la lista di parole vuote italiane di Voyant;
- `conta_parole.py`, un programma in Python che fa i conti del capitolo, per chi programma.

Senza programmare non serve niente di questa cartella: i conti si fanno in Voyant, come spiega il capitolo.

## La lista delle parole vuote

`stop.it.txt` è la lista che Voyant usa per l'italiano: 279 parole, una per riga, dopo una prima riga di commento («# Italian»). È la stessa lista che Voyant mostra con **Modifica la lista**; qui la si può leggere con calma, con qualunque programma per i testi.

Serve a due cose. A sapere che cosa Voyant salta quando mostra le parole più frequenti: ci sono articoli e preposizioni, ma anche «non», «più», «anche», «tutti», che in certi documenti dicono qualcosa. E a dichiarare la lista usata, come chiede il capitolo. Chi la modifica ne salva una copia con un nome nuovo, per esempio `stop.it - modificata il 10 gennaio 2027.txt`, e annota le parole aggiunte e quelle tolte.

La lista viene dal codice di Voyant (<https://github.com/voyanttools/trombone>, file `stop.it.txt`, scaricato il 7 dicembre 2026) ed è distribuita con la licenza di Voyant, la GNU GPL 3.

## Per chi usa Python

`conta_parole.py` legge i file di testo di una cartella e, per ciascuno:

1. conta le parole e le parole diverse (le forme, come il Sommario di Voyant) e calcola la densità del vocabolario;
2. elenca le parole più frequenti, senza quelle della lista di Voyant, con le volte e le volte ogni mille parole, dividendo per tutte le parole del documento;
3. scrive gli stessi risultati in `parole_piu_usate.csv`, da aprire con un foglio elettronico.

Le parole si contano come in Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere, e apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano. Serve Python 3, senza pacchetti aggiuntivi.

**Come si usa.** Dalla cartella del programma:

- `python3 conta_parole.py` usa i testi scritti dal programma del capitolo 2, in `../capitolo-2/testi`;
- `python3 conta_parole.py <cartella>` usa i file `.txt` di un'altra cartella, per esempio quelli copiati a mano come nel capitolo 2;
- un secondo numero dice quante parole elencare: `python3 conta_parole.py <cartella> 20`. Di partenza sono 10.

**Che cosa si deve vedere.** Sui testi copiati a mano dal PDF, come quelli su cui conta il libro, il programma dà le tabelle del capitolo: le parole diverse, la densità, le dieci parole più usate di ogni piano con le loro volte ogni mille. Le parole totali sono quelle di Voyant, tranne una: per il piano 2014-2018 il programma ne trova 45.601 e Voyant 45.600, e una forma in più fra le parole diverse. È il segno «¼», che compare una volta in quel piano: Python lo prende per una lettera, Voyant no.

Sui testi del programma del capitolo 2, estratti con `pdftotext`, i numeri sono un po' più bassi, per le ragioni spiegate nel LEGGIMI del capitolo 2, ma le parole più usate sono le stesse e nello stesso ordine. La prima riga di ogni piano deve essere questa:

```
PNP_2014-2018: 45.478 parole, 5.879 parole diverse, densità 0,129
PNP_2020-2025: 107.391 parole, 7.300 parole diverse, densità 0,068
PNP_2026-2031: 84.552 parole, 6.395 parole diverse, densità 0,076
```
