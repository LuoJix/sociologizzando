"""Controlla un dizionario delle categorie prima di usarlo, come nel capitolo 4 di «A parole».

Il dizionario è una tabella con tre colonne, separate dal punto e virgola: categoria, forma, regola.
Il programma cerca tre cose:
  1. le forme ripetute: la stessa forma scritta due volte, magari in due categorie;
  2. le forme contenute in altre, come «povertà» dentro «povertà alimentare»: non sono un errore,
     ma la regola della più lunga deve risolverle, e il foglio del capitolo 6 le sottrae. Sono tante,
     e l'elenco completo va nel file forme_contenute.csv, in questa cartella;
  3. le forme che si accavallano senza contenersi, come «consumo di sale» e «sale nel cibo»:
     la fine dell'una è l'inizio dell'altra. Qui la regola della più lunga non basta.
     Per ogni accavallamento il programma cerca nei testi l'espressione intera («consumo di sale nel
     cibo») e dice quante volte compare e se il dizionario la contiene già.

Le parole si leggono come in Voyant con i Limiti di parola semplici: una parola è una sequenza di
lettere; apostrofi, trattini e cifre la interrompono. Maiuscole e minuscole non contano.

Uso:  python3 controlla_dizionario.py [dizionario] [cartella dei testi]
Di partenza il dizionario è dizionario.csv, in questa cartella, e i testi sono in ../capitolo-2/testi,
dove li scrive il programma del capitolo 2. Senza testi il programma fa lo stesso i tre controlli,
ma non può dire se gli accavallamenti compaiono davvero.
"""
import collections, csv, pathlib, re, sys

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")


def parole(s):
    return tuple(PAROLA.findall(s.lower()))


def volte_dentro(corta, lunga):
    """Quante volte la sequenza di parole «corta» compare nella sequenza «lunga»."""
    n = len(corta)
    return sum(1 for i in range(len(lunga) - n + 1) if lunga[i:i + n] == corta)


def leggi_dizionario(percorso):
    with open(percorso, encoding="utf-8") as f:
        return [(r["categoria"], r["forma"], r["regola"]) for r in csv.DictReader(f, delimiter=";")]


def main():
    percorso = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else QUI / "dizionario.csv"
    cartella = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else QUI.parent / "capitolo-2" / "testi"
    voci = leggi_dizionario(percorso)
    regole = collections.Counter(r for _, _, r in voci)
    print(f"{percorso.name}: {len(voci)} forme ({', '.join(f'{n} {r}' for r, n in regole.items())})")

    # 1. forme ripetute
    dove = collections.defaultdict(list)
    scritta = {}  # la forma come è scritta nel dizionario, con apostrofi e trattini
    for cat, forma, _ in voci:
        dove[parole(forma)].append(cat)
        scritta.setdefault(parole(forma), forma)
    ripetute = {f: c for f, c in dove.items() if len(c) > 1}
    print(f"\n1. Forme ripetute: {len(ripetute)}")
    for f, c in sorted(ripetute.items()):
        print(f"   «{scritta[f]}» in {', '.join(c)}")

    # 2. forme contenute in altre
    forme = sorted(dove, key=lambda f: (len(f), f))
    contenute = collections.defaultdict(list)
    for corta in forme:
        for lunga in forme:
            if len(lunga) > len(corta) and volte_dentro(corta, lunga):
                contenute[corta].append(lunga)
    print(f"\n2. Forme contenute in altre: {len(contenute)} "
          "(non sono errori: la regola della più lunga le risolve, il foglio del capitolo 6 le sottrae)")
    with open(QUI / "forme_contenute.csv", "w", encoding="utf-8", newline="") as out:
        w = csv.writer(out, delimiter=";")
        w.writerow(["forma contenuta", "forma che la contiene"])
        for corta, lunghe in sorted(contenute.items()):
            for lunga in lunghe:
                w.writerow([scritta[corta], scritta[lunga]])
    esempio = max(contenute, key=lambda c: len(contenute[c]) if len(c) == 1 else 0)
    print(f"   Per esempio «{scritta[esempio]}» sta dentro {len(contenute[esempio])} forme più lunghe."
          " L'elenco completo è in forme_contenute.csv.")

    # 3. forme che si accavallano senza contenersi: la fine di «a» è l'inizio di «b»
    insieme = set(dove)
    accavallate = []
    for a in forme:
        for b in forme:
            if a == b or len(a) < 2 or len(b) < 2:
                continue
            for k in range(1, min(len(a), len(b))):
                if a[-k:] == b[:k]:
                    intera = a + b[k:]
                    if not volte_dentro(a, b) and not volte_dentro(b, a):
                        accavallate.append((a, b, intera))
    testi = sorted(cartella.glob("*.txt")) if cartella.is_dir() else []
    sequenze = {t.stem: parole(t.read_text(encoding="utf-8")) for t in testi}
    print(f"\n3. Forme che si accavallano senza contenersi: {len(accavallate)} coppie possibili")
    if not testi:
        print(f"   Nessun testo in {cartella}: il programma non può dire quali compaiono davvero.")
        non_risolte = [x for x in accavallate if not any(volte_dentro(x[2], f) for f in insieme)]
        print(f"   Coppie senza l'espressione intera nel dizionario: {len(non_risolte)}. Per sapere quali"
              " compaiono davvero, si rilancia il programma con la cartella dei testi.")
        return
    da_risolvere = 0
    for a, b, intera in accavallate:
        nei_testi = {nome: volte_dentro(intera, seq) for nome, seq in sequenze.items()}
        trovata = sum(nei_testi.values())
        if not trovata:
            continue
        risolta = any(volte_dentro(intera, f) for f in insieme)
        stato = "già risolta: il dizionario contiene l'espressione intera" if risolta else "DA RISOLVERE"
        if not risolta:
            da_risolvere += 1
        dettaglio = ", ".join(f"{n} in {nome}" for nome, n in nei_testi.items() if n)
        print(f"   «{scritta[a]}» + «{scritta[b]}» = «{' '.join(intera)}»: {dettaglio}. {stato}")
    print(f"   Le altre coppie possibili non compaiono nei testi ({', '.join(sequenze)}).")
    print(f"\nAccavallamenti da risolvere: {da_risolvere}")


if __name__ == "__main__":
    main()
