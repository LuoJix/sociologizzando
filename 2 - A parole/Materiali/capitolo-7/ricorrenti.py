"""Il primo passo di un generatore (capitolo 7 di «A parole»): le espressioni che tornano in tutti i documenti.

Un'espressione è un pezzo di due-cinque parole consecutive che comincia e finisce con una parola piena: non una
delle parole vuote qui sotto, e di almeno tre lettere. Si tiene se compare almeno tre volte in ciascuno dei
documenti. Due parole separate da una cifra o da una riga vuota non formano un'espressione: le cifre e le righe
vuote di solito separano le celle di una tabella.

Poi si tolgono i pezzi che stanno quasi sempre dentro un'espressione più lunga dello stesso elenco: si toglie il
pezzo se l'espressione più lunga compare almeno 8 volte su 10 quanto lui, sommando i documenti. «Salute in tutte»
sparisce, perché è quasi sempre dentro «salute in tutte le politiche»; «sanità pubblica» resta, anche se a volte
sta dentro «dipartimenti di sanità pubblica».

Le parole si dividono come in Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere.
Maiuscole e minuscole non si distinguono.

Uso:  python3 ricorrenti.py [cartella dei testi] [--uscita FILE]
      di partenza la cartella è ../capitolo-2/testi, i tre Piani nazionali della prevenzione;
      per i Piani sanitari nazionali: python3 ricorrenti.py testi-psn --uscita ricorrenti-psn.csv
Legge tutti i file .txt della cartella, in ordine di nome. Scrive ricorrenti.csv (separatore punto e virgola),
un'espressione per riga con le volte in ogni documento, dalla più frequente, contando ogni mille parole.
"""
import argparse, collections, csv, pathlib, re, sys

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")
SEPARA = re.compile(r"\d+|\n\s*\n")
MINIMO = 3      # volte, almeno, in ciascun documento
LUNGHEZZE = range(2, 6)
QUOTA = 0.8     # un pezzo si toglie se l'espressione più lunga che lo contiene compare almeno 8 volte su 10 quanto lui
VUOTE = set("""il lo la i gli le l un uno una di a da in con su per tra fra del dello della dei degli delle
al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello nella nei negli nelle sul sullo sulla sui sugli
sulle e ed o od ma non né che ciò sia sua suo come quale anzi ovvero mai più ogni certo cui
dell dall nell sull all coll quell quest d c
è sono stato stata stati state essere viene vengono ha hanno può possono deve devono si anche""".split())


def piena(parola):
    return parola not in VUOTE and len(parola) >= 3


def pezzi(testo):
    """Conta i pezzi di 2-5 parole che cominciano e finiscono con una parola piena."""
    conta, totale = collections.Counter(), 0
    for blocco in SEPARA.split(testo.lower()):
        parole = PAROLA.findall(blocco)
        totale += len(parole)
        for a in range(len(parole)):
            if not piena(parole[a]):
                continue
            for n in LUNGHEZZE:
                pz = tuple(parole[a:a + n])
                if len(pz) < n:
                    break
                if piena(pz[-1]):
                    conta[pz] += 1
    return conta, totale


def main():
    a = argparse.ArgumentParser(description="Le espressioni che tornano in tutti i documenti.")
    a.add_argument("cartella", nargs="?", default=str(QUI.parent / "capitolo-2" / "testi"))
    a.add_argument("--uscita", default="ricorrenti.csv")
    o = a.parse_args()
    file = sorted(pathlib.Path(o.cartella).glob("*.txt"))
    if len(file) < 2:
        sys.exit(f"Nella cartella {o.cartella} servono almeno due file .txt (il LEGGIMI dice come ottenerli).")
    nomi = [f.stem for f in file]
    conteggi, totali = {}, {}
    for f in file:
        conteggi[f.stem], totali[f.stem] = pezzi(f.read_text(encoding="utf-8"))
    comuni = {pz for pz in conteggi[nomi[0]] if all(conteggi[d][pz] >= MINIMO for d in nomi)}
    somma = {pz: sum(conteggi[d][pz] for d in nomi) for pz in comuni}
    tenuti = set(comuni)
    for lungo in comuni:
        for i in range(len(lungo)):
            for j in range(i + 2, len(lungo) + 1):
                corto = lungo[i:j]
                if corto != lungo and corto in tenuti and somma[lungo] >= QUOTA * somma[corto]:
                    tenuti.discard(corto)
    peso = lambda pz: sum(1000 * conteggi[d][pz] / totali[d] for d in nomi)
    righe = sorted(tenuti, key=lambda pz: (-peso(pz), " ".join(pz)))
    uscita = QUI / o.uscita
    with open(uscita, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["espressione"] + nomi)
        for pz in righe:
            w.writerow([" ".join(pz)] + [conteggi[d][pz] for d in nomi])
    print(f"Documenti: {', '.join(nomi)}")
    print(f"Espressioni presenti almeno {MINIMO} volte in ciascuno: {len(comuni)}; "
          f"tolte quelle quasi sempre dentro una più lunga, ne restano {len(tenuti)}.")
    print(f"Scritto {o.uscita}")


if __name__ == "__main__":
    main()
