"""Conta le parole prezzemolo (capitolo 7 di «A parole»): per ogni parola dell'elenco e ogni documento, quante
volte compare, con tutte le sue forme, e quante volte ogni mille parole.

L'elenco è un file .csv con separatore punto e virgola e due colonne: parola, forme; le forme di una stessa parola
sono separate dalla barra verticale («resilienza|resiliente|resilienti»). Una forma può essere un'espressione di
più parole («portatori di interesse»). Le forme si cercano intere: «equità» non si conta dentro «iniquità».
Maiuscole e minuscole non si distinguono; l'apostrofo curvo vale come quello diritto.

Le parole dei documenti si contano come in Voyant con i Limiti di parola semplici: una parola è una sequenza
di lettere.

Uso:  python3 conta_prezzemolo.py [cartelle dei testi...] [--elenco FILE]
      di partenza le cartelle sono ../capitolo-2/testi (i Piani nazionali della prevenzione) e testi-psn
      (i Piani sanitari nazionali, da estrai_psn.py), e l'elenco è parole-prezzemolo.csv.
Legge tutti i file .txt delle cartelle. Stampa la tabella e scrive conteggi-prezzemolo.csv.
"""
import argparse, csv, pathlib, re, sys

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")


def testo(percorso):
    t = percorso.read_text(encoding="utf-8").lower().replace("’", "'")
    t = re.sub(r"([^\W\d_])-\n([^\W\d_])", r"\1\2", t)  # parole spezzate a fine riga
    return re.sub(r"\s+", " ", t)


def main():
    a = argparse.ArgumentParser(description="Conta le parole prezzemolo, con le loro forme, in ogni documento.")
    a.add_argument("cartelle", nargs="*", default=[str(QUI.parent / "capitolo-2" / "testi"), str(QUI / "testi-psn")])
    a.add_argument("--elenco", default=str(QUI / "parole-prezzemolo.csv"))
    o = a.parse_args()
    file = [f for c in o.cartelle for f in sorted(pathlib.Path(c).glob("*.txt"))]
    if not file:
        sys.exit("Non trovo file .txt nelle cartelle indicate (il LEGGIMI dice come ottenerli).")
    with open(o.elenco, encoding="utf-8") as f:
        parole = [(r["parola"], r["forme"].lower().replace("’", "'").split("|")) for r in csv.DictReader(f, delimiter=";")]
    testi = {f.stem: testo(f) for f in file}
    nomi = list(testi)
    totali = {d: len(PAROLA.findall(t)) for d, t in testi.items()}
    righe = []
    for parola, forme in parole:
        cerca = re.compile(r"(?<![^\W\d_])(?:" + "|".join(re.escape(x) for x in forme) + r")(?![^\W\d_])")
        righe.append([parola] + [len(cerca.findall(testi[d])) for d in nomi])
    somma = ["totale"] + [sum(r[i] for r in righe) for i in range(1, len(nomi) + 1)]
    mille = lambda n, d: f"{1000 * n / totali[d]:.2f}".replace(".", ",")
    with open(QUI / "conteggi-prezzemolo.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["parola"] + [f"{d} volte" for d in nomi] + [f"{d} ogni mille" for d in nomi])
        for r in righe + [somma]:
            w.writerow(r + [mille(n, d) for n, d in zip(r[1:], nomi)])
        w.writerow(["parole del documento"] + [totali[d] for d in nomi])
    larga = max(len(p) for p, _ in parole) + 2
    print("volte".ljust(larga) + "".join(f"{d:>15}" for d in nomi))
    for r in righe + [somma]:
        print(r[0].ljust(larga) + "".join(f"{n:>15}" for n in r[1:]))
    print("parole".ljust(larga) + "".join(f"{totali[d]:>15}" for d in nomi))
    print("Scritto conteggi-prezzemolo.csv, con le volte e i valori ogni mille parole.")


if __name__ == "__main__":
    main()
