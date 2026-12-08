# Capitolo 4: il dizionario delle categorie

Questa cartella contiene il dizionario usato per i conteggi del libro, tutte le sue versioni precedenti e un programma che controlla un dizionario prima di usarlo.

Contiene:

- `dizionario.csv`, il dizionario dei conteggi del libro: la bozza 7, con 377 forme;
- la cartella `bozze`, con le versioni precedenti e un file che dice che cosa cambia dall'una all'altra;
- `controlla_dizionario.py`, un programma in Python che fa i controlli del capitolo, per chi programma.

## Il dizionario

`dizionario.csv` è una tabella con una riga per ogni forma e tre colonne: la categoria (da P0 a P10 i prerequisiti, da S0 a S5 gli stili di vita), la forma, la regola. Le regole sono quelle del capitolo: *conta* (292 forme) ed *esclusa* (85). Nella bozza 7 non ci sono più forme da leggere: sono state lette tutte, nel capitolo 5, e decise.

**Come si apre in LibreOffice Calc.** Da un foglio di Calc, con **File → Apri** si sceglie il file e, come tipo di file, **Testo CSV**. Si apre la finestra **Importazione testo**: in **Set di caratteri** si sceglie **Unicode (UTF-8)**, così le lettere accentate restano giuste, e in **Opzioni di separazione** si sceglie **Separato da** e si spunta solo **Punto e virgola**. Con **OK** compaiono le tre colonne. Se invece compare una finestra con il solo set di caratteri e le interruzioni di paragrafo, il file si è aperto in Writer, il programma per i testi: si chiude e si riapre da un foglio di Calc. Da lì la tabella si ordina, si filtra per categoria, si confronta con una bozza precedente aperta accanto.

Chi vuole cambiare il dizionario ne salva prima una copia con un nome nuovo, come si è fatto per le bozze, e annota che cosa ha cambiato e perché. Per salvarlo di nuovo come tabella di testo si usa **File → Salva con nome**, tipo «Testo CSV», confermando il formato e scegliendo di nuovo il punto e virgola come separatore.

## Le bozze

La cartella `bozze` contiene:

- `Dizionario delle categorie - bozza 1.md` e `Dizionario delle categorie - bozza 2.md`: le definizioni delle categorie e le forme, scritte prima di contare. Della bozza 1 c'è solo il testo; della bozza 2 anche la tabella. Si leggono con qualunque programma per i testi. Sono documenti di lavoro, lasciati come erano: dicono che cosa si pensava prima di contare, e per questo valgono. Dalle copie sono state tolte solo le note di servizio fra chi lavorava al libro;
- `dizionario-bozza2.csv` … `dizionario-bozza6.csv`: le tabelle delle bozze dalla 2 alla 6, nello stesso formato di `dizionario.csv`, che è la bozza 7;
- `Che cosa cambia da una bozza all'altra.md`: per ogni passaggio, la ragione del cambiamento e l'elenco delle forme aggiunte, tolte o cambiate di categoria o di regola.

| Bozza | Data | Forme | Che cosa è cambiato |
|---|---|---|---|
| 1 | 20 novembre 2026 | (solo testo) | le definizioni e le forme, prima di contare |
| 2 | 20 novembre 2026 | 309, di cui 39 da leggere | le categorie aggiunte: il lavoro, l'ambiente, le dipendenze |
| 3 | 20 novembre 2026 | 353 | la lettura nel contesto: nessuna forma da leggere |
| 4 | 20 novembre 2026 | 363 | cinque correzioni dopo la rilettura di cento righe estratte a caso |
| 5 | 21 novembre 2026 | 364 | l'accavallamento del sale |
| 6 | 23 novembre 2026 | 374 | la regola di «sostenibilità» rovesciata |
| 7 | 26 novembre 2026 | 377 | tre espressioni intere, per tre accavallamenti |

## Il controllo senza programmi

Il capitolo spiega come si cercano a mano le forme che si accavallano: si scorrono le forme di più parole, si cercano le coppie in cui la fine dell'una è l'inizio dell'altra, come «consumo di **sale**» e «**sale** nel cibo», e per ogni coppia si cerca nei testi, con Voyant, l'espressione intera. Nel foglio aiuta la ricerca (Ctrl+F): si scrive la parola comune, per esempio «sale», e si passa da una forma che la contiene all'altra.

## Per chi usa Python

`controlla_dizionario.py` legge un dizionario e cerca tre cose:

1. **le forme ripetute**: la stessa forma scritta due volte, magari in due categorie. Devono essere zero;
2. **le forme contenute in altre**, come «povertà» dentro «povertà alimentare». Non sono errori: la regola della più lunga le risolve, e il foglio del capitolo 6 le sottrae. Il programma dice quante sono e scrive l'elenco completo in `forme_contenute.csv`, in questa cartella;
3. **le forme che si accavallano senza contenersi**, come «consumo di sale» e «sale nel cibo». Il programma trova tutte le coppie possibili, poi cerca nei testi l'espressione intera («consumo di sale nel cibo»): per quelle che compaiono dice quante volte, in quale testo, e se il dizionario contiene già l'espressione intera. Se non la contiene, l'accavallamento è **da risolvere**, aggiungendola.

Le parole si leggono come in Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere, e apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano. Serve Python 3, senza pacchetti aggiuntivi.

**Come si usa.** Dalla cartella del programma:

- `python3 controlla_dizionario.py` controlla `dizionario.csv` sui testi scritti dal programma del capitolo 2, in `../capitolo-2/testi`;
- `python3 controlla_dizionario.py bozze/dizionario-bozza4.csv` controlla una bozza precedente, o un dizionario nuovo;
- `python3 controlla_dizionario.py <dizionario> <cartella>` usa i file `.txt` di un'altra cartella, per esempio quelli copiati a mano come nel capitolo 2. Se la cartella non c'è, il programma fa lo stesso i controlli 1 e 2, e del terzo dice solo quante coppie non hanno l'espressione intera nel dizionario, senza sapere quali compaiono davvero.

**Che cosa si deve vedere.** Su `dizionario.csv`, con i testi del capitolo 2:

```
dizionario.csv: 377 forme (292 conta, 85 esclusa)

1. Forme ripetute: 0

2. Forme contenute in altre: 74 (non sono errori: la regola della più lunga le risolve, il foglio del capitolo 6 le sottrae)
   Per esempio «sostenibilità» sta dentro 21 forme più lunghe. L'elenco completo è in forme_contenute.csv.

3. Forme che si accavallano senza contenersi: 105 coppie possibili
```

seguono le quattro coppie che compaiono nei testi (il sale, due espressioni con «sostenibilità ambientale», «salute e sicurezza sul lavoro»), tutte «già risolta», e in fondo:

```
Accavallamenti da risolvere: 0
```

Rifacendo il controllo sulle bozze si vede la storia del capitolo. Sulla bozza 4 gli accavallamenti da risolvere sono 2: il sale e «salute e sicurezza» con «sicurezza sul lavoro». Sulla bozza 5 il sale è risolto e ne resta 1. Sulla bozza 6 diventano 3, perché le forme nuove con «sostenibilità» ne hanno creati due. La bozza 7 li risolve tutti. L'accavallamento di «salute e sicurezza sul lavoro» c'era dalla bozza 2 ed è rimasto nascosto a lungo perché non spostava i conti: le due forme sono tutte e due escluse, e un'occorrenza esclusa due volte resta fuori dal conteggio come una esclusa una volta sola.

I testi copiati a mano danno gli stessi risultati: le espressioni coinvolte compaiono le stesse volte.
