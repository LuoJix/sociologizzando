"""Concordanze e gruppi, come nel capitolo 5 di «A parole».

Per ogni forma da leggere il programma:
  - conta i gruppi: le due parole che vengono subito prima e le due subito dopo, in tutti i documenti,
    e scrive in gruppi.txt quelli che si ripetono, dal più grande;
  - scrive le concordanze in concordanze.tsv: una riga per occorrenza, con il documento, le parole prima,
    la parola, le parole dopo e una colonna vuota per la risposta. Le righe sono ordinate per forma e poi
    secondo le parole dopo, così i gruppi stanno vicini, e numerate nell'ordine di lettura.

Quali forme leggere:
  - senza parole sulla riga di comando, le forme con la regola «leggere» di un dizionario: di partenza la
    bozza 2, in ../capitolo-4/bozze/dizionario-bozza2.csv, che ne ha 39. Come nel conteggio, vince
    l'espressione più lunga: «ambiente» dentro «ambiente scolastico», forma del dizionario, non si legge;
  - con una o più parole, quelle parole, in tutte le loro occorrenze, come il riquadro Contesti di Voyant.

Le parole si leggono come in Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere;
apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano.

Uso:  python3 concordanze.py [parole] [--lato N] [--testi CARTELLA] [--dizionario FILE]
  --lato        parole di contesto per lato (di partenza 35: il capitolo consiglia trenta-quaranta)
  --testi       cartella dei file .txt (di partenza ../capitolo-2/testi)
  --dizionario  il dizionario da cui prendere le forme da leggere
Esempio:  python3 concordanze.py sostenibilità --lato 40
"""
import argparse, collections, csv, pathlib, re

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")


def piatto(s):
    # il pallino degli elenchi del carattere Symbol, rimasto in certi testi copiati dai PDF, diventa «•»
    return re.sub(r"\s+", " ", s.replace("", "•")).strip()


def leggi_dizionario(percorso):
    """prima parola -> [(parole della forma, regola)], dalla più lunga alla più corta."""
    voci = collections.defaultdict(list)
    with open(percorso, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter=";"):
            parole = tuple(PAROLA.findall(r["forma"].lower()))
            voci[parole[0]].append((parole, r["regola"]))
    for elenco in voci.values():
        elenco.sort(key=lambda v: -len(v[0]))
    return voci


def occorrenze(parole, voci, cercate):
    """Le posizioni (inizio, lunghezza) delle forme da leggere. Con un dizionario si legge come nel conteggio:
    a ogni posizione vince la forma più lunga, e le sue parole non si rileggono. Senza, ogni occorrenza conta."""
    if cercate:
        return [(i, len(f)) for i in range(len(parole)) for f in cercate if tuple(parole[i:i + len(f)]) == f]
    trovate, i = [], 0
    while i < len(parole):
        for forma, regola in voci.get(parole[i], []):
            n = len(forma)
            if tuple(parole[i:i + n]) == forma:
                if regola == "leggere":
                    trovate.append((i, n))
                i += n
                break
        else:
            i += 1
    return trovate


def main():
    a = argparse.ArgumentParser(description="Concordanze e gruppi delle forme da leggere.")
    a.add_argument("parole", nargs="*")
    a.add_argument("--lato", type=int, default=35)
    a.add_argument("--testi", type=pathlib.Path, default=QUI.parent / "capitolo-2" / "testi")
    a.add_argument("--dizionario", type=pathlib.Path,
                   default=QUI.parent / "capitolo-4" / "bozze" / "dizionario-bozza2.csv")
    arg = a.parse_args()
    testi = sorted(arg.testi.glob("*.txt"))
    if not testi:
        raise SystemExit(f"Nessun file .txt in {arg.testi}")
    cercate = [tuple(PAROLA.findall(p.lower())) for p in arg.parole]
    voci = {} if cercate else leggi_dizionario(arg.dizionario)

    righe = []  # (forma, documento, prima, parola, dopo)
    per_doc = collections.defaultdict(collections.Counter)
    prima2, dopo2 = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for t in testi:
        testo = t.read_text(encoding="utf-8")
        token = list(PAROLA.finditer(testo))
        parole = [m.group().lower() for m in token]
        for i, n in occorrenze(parole, voci, cercate):
            forma = " ".join(parole[i:i + n])
            j = i + n - 1  # l'ultima parola della forma
            inizio = token[max(0, i - arg.lato)].start()
            fine = token[min(len(token) - 1, j + arg.lato)].end()
            righe.append((forma, t.stem, piatto(testo[inizio:token[i].start()]),
                          piatto(testo[token[i].start():token[j].end()]), piatto(testo[token[j].end():fine])))
            per_doc[forma][t.stem] += 1
            prima2[forma][" ".join(parole[max(0, i - 2):i])] += 1
            dopo2[forma][" ".join(parole[j + 1:j + 3])] += 1

    righe.sort(key=lambda r: (r[0], PAROLA.findall(r[4].lower()), r[1]))
    with open(QUI / "concordanze.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["N.", "Documento", "Forma", "Prima", "Parola", "Dopo", "Risposta"])
        for n, r in enumerate(righe, 1):
            w.writerow([n, r[1], r[0], r[2], r[3], r[4], ""])

    forme = sorted(per_doc, key=lambda f: -sum(per_doc[f].values()))
    with open(QUI / "gruppi.txt", "w", encoding="utf-8") as f:
        for forma in forme:
            f.write(f"«{forma}»: {sum(per_doc[forma].values())} ({', '.join(f'{d} {n}' for d, n in per_doc[forma].items())})\n")
            f.write("   dopo:  " + "; ".join(f"[{k}] {v}" for k, v in dopo2[forma].most_common(15) if v >= 2) + "\n")
            f.write("   prima: " + "; ".join(f"[{k}] {v}" for k, v in prima2[forma].most_common(15) if v >= 2) + "\n\n")

    print(f"{len(righe)} occorrenze di {len(forme)} {'forma' if len(forme) == 1 else 'forme'} in {len(testi)} documenti, {arg.lato} parole per lato.")
    for forma in forme[:10]:
        grande = dopo2[forma].most_common(1)[0]
        print(f"   «{forma}»: {sum(per_doc[forma].values())}; il gruppo dopo più grande è [{grande[0]}], {grande[1]} volte")
    if len(forme) > 10:
        print(f"   … e altre {len(forme) - 10} forme.")
    print("Scritti concordanze.tsv e gruppi.txt in questa cartella.")


if __name__ == "__main__":
    main()
