"""Le parole più usate, come nel capitolo 3 di «A parole».

Per ogni file di testo (.txt) di una cartella il programma conta:
  - le parole e le parole diverse (le forme, come il Sommario di Voyant), e la densità del vocabolario;
  - le parole più frequenti, senza le parole vuote della lista di Voyant (stop.it.txt, in questa cartella),
    con le volte e le volte ogni mille parole, dividendo per tutte le parole del documento.

Le parole si contano come Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere;
apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano.

Uso:  python3 conta_parole.py [cartella dei testi] [quante parole elencare]
Di partenza la cartella è ../capitolo-2/testi, dove scrive i testi il programma del capitolo 2, e le parole
elencate sono 10. Scrive anche parole_piu_usate.csv in questa cartella, da aprire con un foglio elettronico.
"""
import collections, csv, pathlib, re, sys

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")


def migliaia(n):
    """45601 diventa 45.601, come si scrive in italiano."""
    return f"{n:,}".replace(",", ".")


def parole_vuote():
    righe = (QUI / "stop.it.txt").read_text(encoding="utf-8").split("\n")
    return {r.strip().lower() for r in righe if r.strip() and not r.startswith("#")}


def main():
    cartella = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else QUI.parent / "capitolo-2" / "testi"
    quante = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    testi = sorted(cartella.glob("*.txt"))
    if not testi:
        sys.exit(f"Nessun file .txt in {cartella}")
    vuote = parole_vuote()
    righe_csv = []
    for f in testi:
        parole = [p.lower() for p in PAROLA.findall(f.read_text(encoding="utf-8"))]
        conta = collections.Counter(parole)
        totale = len(parole)
        densita = f"{len(conta) / totale:.3f}".replace(".", ",")
        print(f"\n{f.stem}: {migliaia(totale)} parole, {migliaia(len(conta))} parole diverse, densità {densita}")
        piene = [(p, n) for p, n in conta.most_common() if p not in vuote][:quante]
        for i, (p, n) in enumerate(piene, 1):
            mille = f"{1000 * n / totale:.1f}".replace(".", ",")
            print(f"  {i:>2}. {p:<20} {n:>6}   {mille} ogni mille")
            righe_csv.append([f.stem, totale, i, p, n, mille])
    with open(QUI / "parole_piu_usate.csv", "w", encoding="utf-8", newline="") as out:
        w = csv.writer(out, delimiter=";")
        w.writerow(["documento", "parole del documento", "posto", "parola", "volte", "ogni mille parole"])
        w.writerows(righe_csv)


if __name__ == "__main__":
    main()
