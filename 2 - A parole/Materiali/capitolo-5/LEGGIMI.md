# Capitolo 5: leggere nel contesto

Questa cartella contiene i risultati delle letture del capitolo 5 e un programma che prepara le concordanze.

Contiene:

- `Le letture del 20 novembre.md`, le decisioni sulle forme da leggere, con le loro ragioni;
- `Sostenibilità - 89 righe.xlsx`, il foglio dell'esempio intero del capitolo, con le mie risposte e il verdetto del dizionario;
- `concordanze.py`, un programma in Python che conta i gruppi e scrive le concordanze, per chi programma.

Senza programmare le concordanze si fanno in Voyant, nel riquadro Contesti, e si portano nel foglio elettronico come spiega il capitolo.

## Le letture

`Le letture del 20 novembre.md` si legge con qualunque programma per i testi. Racconta come si sono lette le 2.664 occorrenze delle 39 forme da leggere della bozza 2: prima i gruppi grandi, poi le eccezioni, poi i casi piccoli uno per uno. Poi elenca le decisioni in una tabella (parola, che cosa vale di norma, eccezioni, perché), le forme «sicure» che si sono rivelate sbagliate e quattro scelte su cui chi legge può non essere d'accordo. Le decisioni sono diventate la bozza 3 del dizionario, nella cartella `capitolo-4`.

## Il foglio delle 89 righe

`Sostenibilità - 89 righe.xlsx` contiene le 89 occorrenze di «sostenibilità» nei tre piani, una per riga, come le ho lette: numerate nell'ordine delle parole dopo, con dodici parole di contesto per lato. Si apre con LibreOffice Calc, e anche con Excel e Numbers.

Le colonne sono:

- **N.**, **Piano**, **Prima**, **Parola**, **Dopo**: la riga della concordanza;
- **Prima risposta (23 novembre)**: Sì se il passo parla delle risorse naturali, No se parla di soldi e organizzazione. La riga 30 è vuota: l'avevo lasciata in dubbio;
- **Risposta definitiva**: la risposta dopo aver riletto le righe in cui ero in disaccordo con il dizionario. Ne ho cambiate otto: sette da No a Sì e una, la 4, da Sì a No. La 70 l'ho cambiata dopo aver letto il passo con quaranta parole per lato invece di dodici;
- **Dizionario, bozza 5** e **Dizionario, bozza 6**: Sì se il dizionario conta quell'occorrenza fra le risorse (P7), No se non la conta. Nella bozza 5 «sostenibilità» da sola si contava; nella bozza 6 la regola è rovesciata;
- **Note**: perché una risposta è cambiata, e quali righe sono elenchi di parole prezzemolo, lasciati fuori dal conteggio.

In cima al foglio sei conti, fatti con formule che il foglio ricalcola. Devono dare i numeri del capitolo:

| Conto | Valore |
|---|---:|
| Righe con una prima risposta | 88 |
| Sì nella prima risposta | 44 |
| Sì del dizionario, bozza 5, sulle stesse righe | 66 |
| Prima risposta uguale alla bozza 5 | 62 |
| Sì nella risposta definitiva | 50 |
| Risposta definitiva uguale alla bozza 6 | 80 |

Le 26 righe diverse fra la prima risposta e la bozza 5 sono quasi tutte la parola «sostenibilità» da sola, che il dizionario contava e io no. Le 8 righe ancora diverse con la bozza 6 sono le 5, 8-13 e 65: gli elenchi di parole prezzemolo.

Chi vuole rifare la prova a modo suo copia il foglio, cancella la colonna delle risposte definitive e la riempie con le proprie: i conti in cima si aggiornano da soli.

## Per chi usa Python

`concordanze.py` legge i file di testo di una cartella e, per ogni forma da leggere:

1. conta i **gruppi**: le due parole che vengono subito prima e le due subito dopo, in tutti i documenti, e scrive in `gruppi.txt` quelli che si ripetono almeno due volte, dal più grande;
2. scrive le **concordanze** in `concordanze.tsv`: una riga per occorrenza, con il documento, la forma, le parole prima, la parola, le parole dopo e una colonna vuota per la risposta. Le righe sono ordinate per forma e poi secondo le parole dopo, così i gruppi stanno vicini, e numerate nell'ordine di lettura, come chiede il capitolo.

`concordanze.tsv` si apre in LibreOffice Calc come il file esportato da Voyant: da un foglio di Calc, **File → Apri**, tipo di file **Testo CSV**; nella finestra **Importazione testo** il set di caratteri **Unicode (UTF-8)** e, come separatore, la sola **Tabulazione**.

Le parole si leggono come in Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere, e apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano. Serve Python 3, senza pacchetti aggiuntivi.

**Come si usa.** Dalla cartella del programma:

- `python3 concordanze.py` legge le 39 forme da leggere della bozza 2 (`../capitolo-4/bozze/dizionario-bozza2.csv`) nei testi scritti dal programma del capitolo 2, in `../capitolo-2/testi`. Come nel conteggio, vince l'espressione più lunga: «ambiente» dentro «ambiente scolastico», che è una forma del dizionario, non si legge;
- `python3 concordanze.py sostenibilità` legge una parola sola, o più parole separate da uno spazio, in tutte le loro occorrenze, come il riquadro Contesti di Voyant;
- `--lato 40` sceglie le parole di contesto per lato. Di partenza sono 35, dentro i trenta-quaranta che il capitolo consiglia;
- `--testi <cartella>` usa i file `.txt` di un'altra cartella, per esempio quelli copiati a mano come nel capitolo 2;
- `--dizionario <file>` prende le forme da leggere da un altro dizionario, per esempio il proprio.

**Che cosa si deve vedere.** Con `python3 concordanze.py`, la prima riga è:

```
2660 occorrenze di 36 forme in 3 documenti, 35 parole per lato.
```

Le forme sono 36 e non 39 perché tre forme da leggere della bozza 2, «vulnerabile», «lavoratrici» e «sportivo», non compaiono mai nei piani. Le occorrenze sono 2.660 e non le 2.664 del capitolo: le letture del 20 novembre sono state fatte prima di togliere dal testo gli indirizzi web, e dentro gli indirizzi c'erano tre occorrenze di «lavoro» e una di «vulnerabili».

In `gruppi.txt` si ritrovano i gruppi del capitolo: per «ambiente», il gruppo dopo più grande è «e salute», 67 volte nei tre piani (9, 46 e 12). Con `python3 concordanze.py sostenibilità` le righe sono 89, come nel foglio.
