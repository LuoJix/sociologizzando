"""Conta il dizionario delle categorie nei testi, come il foglio del capitolo 6 di «A parole».

Per ogni file di testo (.txt) di una cartella il programma:
  - legge le parole come Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere;
    apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano;
  - cerca le forme del dizionario facendo vincere l'espressione più lunga: le parole di «ambienti di vita»
    si contano una volta sola, nell'espressione, e non anche in «ambienti». È la regola del capitolo 4,
    che il foglio elettronico applica con la sottrazione dei netti;
  - somma le occorrenze per categoria, separando le forme che si contano da quelle escluse, e le divide
    per le parole del testo: volte ogni mille parole.

Stampa la tabella del capitolo (prerequisiti, di cui l'ambiente e i prerequisiti sociali ed economici,
stili di vita) e scrive conteggi.csv in questa cartella, con tutte le categorie, da aprire con un foglio
elettronico.

Uso:  python3 conta_dizionario.py [cartella dei testi] [dizionario]
Di partenza i testi sono in ../capitolo-2/testi, dove li scrive il programma del capitolo 2, e il
dizionario è ../capitolo-4/dizionario.csv.
"""
import collections, csv, pathlib, re, sys

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")
# i raggruppamenti della tabella del capitolo
AMBIENTE = {"P6", "P7", "P10"}  # l'eco-sistema, le risorse e l'ambiente di vita


def leggi_dizionario(percorso):
    """prima parola -> [(parole della forma, categoria, regola)], dalla più lunga alla più corta."""
    voci = collections.defaultdict(list)
    with open(percorso, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter=";"):
            parole = tuple(PAROLA.findall(r["forma"].lower()))
            voci[parole[0]].append((parole, r["categoria"], r["regola"]))
    for elenco in voci.values():
        elenco.sort(key=lambda v: -len(v[0]))  # vince la più lunga
    return voci


def conta(parole, voci):
    """Occorrenze per (categoria, regola). A ogni posizione si prova la forma più lunga che comincia lì;
    se c'è, le sue parole sono consumate e non si rileggono."""
    risultati, i = collections.Counter(), 0
    while i < len(parole):
        for forma, cat, regola in voci.get(parole[i], []):
            n = len(forma)
            if tuple(parole[i:i + n]) == forma:
                risultati[(cat, regola)] += 1
                i += n
                break
        else:
            i += 1
    return risultati


def virgola(x):
    return f"{x:.2f}".replace(".", ",")


def main():
    cartella = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else QUI.parent / "capitolo-2" / "testi"
    dizionario = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else QUI.parent / "capitolo-4" / "dizionario.csv"
    testi = sorted(cartella.glob("*.txt"))
    if not testi:
        sys.exit(f"Nessun file .txt in {cartella}")
    voci = leggi_dizionario(dizionario)
    categorie = sorted({v[1] for el in voci.values() for v in el}, key=lambda c: (c[0], int(c[1:])))

    risultati, totali = {}, {}
    for t in testi:
        parole = [p.lower() for p in PAROLA.findall(t.read_text(encoding="utf-8"))]
        totali[t.stem] = len(parole)
        risultati[t.stem] = conta(parole, voci)

    with open(QUI / "conteggi.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["documento", "parole del documento", "categoria", "regola", "occorrenze", "ogni mille parole"])
        for doc in risultati:
            for c in categorie:
                for regola in ("conta", "esclusa"):
                    n = risultati[doc][(c, regola)]
                    w.writerow([doc, totali[doc], c, regola, n, virgola(1000 * n / totali[doc])])

    def mille(doc, scelta):
        n = sum(v for (c, r), v in risultati[doc].items() if r == "conta" and scelta(c))
        return virgola(1000 * n / totali[doc])

    righe = [
        ("Prerequisiti, tutti", lambda c: c[0] == "P"),
        ("  di cui l'ambiente", lambda c: c in AMBIENTE),
        ("  di cui i prerequisiti sociali ed economici", lambda c: c[0] == "P" and c not in AMBIENTE),
        ("Stili di vita, tutti", lambda c: c[0] == "S"),
    ]
    docs = list(risultati)
    print(f"{dizionario.name} sui testi di {cartella}, ogni mille parole")
    print(f"{'':46}" + "".join(f"{d:>16}" for d in docs))
    print(f"{'Parole del documento':46}" + "".join(f"{totali[d]:>16,}".replace(",", ".") for d in docs))
    for nome, scelta in righe:
        print(f"{nome:46}" + "".join(f"{mille(d, scelta):>16}" for d in docs))
    print("Tutte le categorie, contate ed escluse, sono in conteggi.csv.")


if __name__ == "__main__":
    main()
