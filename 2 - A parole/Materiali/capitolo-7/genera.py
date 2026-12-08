"""Il generatore (capitolo 7 di «A parole»): compone frasi prendendo a caso un pezzo per colonna dalla tavola.

La tavola è un file .csv con separatore punto e virgola e le colonne riga, colonna, frammento, espressione
(come tavola-2026.csv). Le colonne della tavola sono numerate da 1 in su e si leggono in ordine: soggetto, verbo,
oggetto, modo, gerundi, circostanza, oggetto finale. Una colonna G, se c'è, contiene le chiuse che cominciano con
«con particolare attenzione», e si aggiunge in fondo alla frase, dopo una virgola, con --attenzione.
La colonna «espressione» dice da quale formula viene ogni pezzo: il programma non la usa.

Uso:  python3 genera.py [quante frasi] [--tavola FILE] [--attenzione] [--seme N]
      di partenza 5 frasi dalla tavola-2026.csv; con --seme N le frasi sono sempre le stesse per lo stesso N.
"""
import argparse, collections, csv, pathlib, random

QUI = pathlib.Path(__file__).resolve().parent


def leggi(percorso):
    colonne = collections.defaultdict(list)
    with open(percorso, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter=";"):
            colonne[r["colonna"]].append(r["frammento"])
    return colonne


def main():
    a = argparse.ArgumentParser(description="Compone frasi a caso dalla tavola di un generatore.")
    a.add_argument("quante", nargs="?", type=int, default=5)
    a.add_argument("--tavola", default=str(QUI / "tavola-2026.csv"))
    a.add_argument("--attenzione", action="store_true", help="aggiunge in fondo una chiusa della colonna G")
    a.add_argument("--seme", type=int)
    o = a.parse_args()
    colonne = leggi(o.tavola)
    numerate = sorted((c for c in colonne if c.isdigit()), key=int)
    if o.attenzione and "G" not in colonne:
        a.error("questa tavola non ha la colonna G")
    caso = random.Random(o.seme)
    possibili = 1
    for c in numerate + (["G"] if o.attenzione else []):
        possibili *= len(colonne[c])
    print(f"Frasi possibili: {possibili:,}".replace(",", "."))
    for _ in range(o.quante):
        frase = " ".join(caso.choice(colonne[c]) for c in numerate)
        if o.attenzione:
            frase += ", " + caso.choice(colonne["G"])
        print("\n" + frase.replace(" ,", ",") + ".")


if __name__ == "__main__":
    main()
