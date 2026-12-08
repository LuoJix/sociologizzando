"""Dal PDF al testo, come nel capitolo 2 di «A parole».

Per ogni piano elencato in tagli.csv il programma:
  1. estrae il testo da pdf/<piano>.pdf con pdftotext (della raccolta Poppler);
  2. riattacca le parole spezzate a fine riga con il trattino («preven-» a capo «zione» diventa «prevenzione»);
  3. toglie le parti elencate in tagli.csv: dalla riga «comincia con» (compresa) alla riga «finisce prima di»
     (esclusa); «(inizio del testo)» vuol dire dalla prima riga del file;
  4. toglie gli indirizzi web;
  5. scrive testi/<piano>.txt e dice quante parole ha il testo.

Le parole si contano come Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere;
cifre, apostrofi e trattini la interrompono.

Uso:  python3 estrai_testo.py
I PDF vanno nella cartella pdf/, accanto a questo programma, con i nomi di tagli.csv (per esempio
pdf/PNP_2014-2018.pdf). Il LEGGIMI dice dove scaricarli.
"""
import csv, pathlib, re, subprocess, sys

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")          # una sequenza di lettere di qualunque alfabeto
INDIRIZZO = re.compile(r"(?:https?://|www\.)\S+")
INIZIO = "(inizio del testo)"


def estrai(pdf):
    try:
        testo = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    except FileNotFoundError:
        sys.exit("Non trovo pdftotext: va installato Poppler (si veda il LEGGIMI).")
    return re.sub(r"([^\W\d_])-\n\s*([^\W\d_])", r"\1\2", testo)


def taglia(piano, testo, tagli):
    """Le righe si confrontano intere, senza spazi ai lati; ogni taglio cerca dopo la fine del precedente."""
    righe = testo.split("\n")
    via, cursore = set(), 0
    for t in tagli:
        if t["comincia con"] == INIZIO:
            a = 0
        else:
            a = next((i for i in range(cursore, len(righe)) if righe[i].strip() == t["comincia con"]), None)
        if a is None:
            sys.exit(f"{piano}: non trovo la riga «{t['comincia con']}». Il PDF è quello giusto?")
        b = next((i for i in range(a + 1, len(righe)) if righe[i].strip() == t["finisce prima di"]), None)
        if b is None:
            sys.exit(f"{piano}: non trovo la riga «{t['finisce prima di']}». Il PDF è quello giusto?")
        via.update(range(a, b))
        cursore = b
    tolte = sum(len(PAROLA.findall(righe[i])) for i in via)
    testo = "\n".join(r for i, r in enumerate(righe) if i not in via)
    return testo, tolte


def main():
    with open(QUI / "tagli.csv", encoding="utf-8") as f:
        righe = list(csv.DictReader(f, delimiter=";"))
    piani = list(dict.fromkeys(r["piano"] for r in righe))
    (QUI / "testi").mkdir(exist_ok=True)
    for piano in piani:
        pdf = QUI / "pdf" / f"{piano}.pdf"
        if not pdf.exists():
            sys.exit(f"Manca {pdf.relative_to(QUI)}: si veda il LEGGIMI per scaricarlo.")
        testo, tolte = taglia(piano, estrai(pdf), [r for r in righe if r["piano"] == piano])
        indirizzi = INDIRIZZO.findall(testo)
        testo = INDIRIZZO.sub(" ", testo)
        (QUI / "testi" / f"{piano}.txt").write_text(testo, encoding="utf-8")
        print(f"{piano}: {len(PAROLA.findall(testo))} parole; tolte {tolte} con i tagli e {len(indirizzi)} indirizzi web")


if __name__ == "__main__":
    main()
