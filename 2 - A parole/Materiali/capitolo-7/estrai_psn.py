"""I testi dei tre Piani sanitari nazionali (1998-2000, 2003-2005, 2006-2008), per il capitolo 7 di «A parole».

Servono al confronto fra due generi (il generatore dei Piani sanitari) e al conteggio delle parole prezzemolo
sui sei piani. Per ogni piano il programma:
  1. estrae il testo da pdf/PSN_<anni>.pdf con pdftotext (della raccolta Poppler);
  2. comincia dalla riga in cui comincia il testo vero, dopo frontespizio e indice (nel 2003-2005 anche dopo
     la presentazione firmata dal ministro, che è una lettera e non il piano); se la riga compare più volte,
     vale l'ultima, perché la prima può stare nell'indice;
  3. toglie le testatine, le righe che ripetono il titolo in cima a ogni pagina: altrimenti diventano le
     espressioni più ripetute del documento (capitolo 7);
  4. toglie le righe con il solo numero di pagina;
  5. riattacca le parole spezzate a fine riga con il trattino;
  6. scrive testi-psn/PSN_<anni>.txt e dice quante parole ha il testo.

Le parole si contano come Voyant con i Limiti di parola semplici: una parola è una sequenza di lettere.

Uso:  python3 estrai_psn.py
I PDF vanno nella cartella pdf/, accanto a questo programma, con i nomi PSN_1998-2000.pdf, PSN_2003-2005.pdf,
PSN_2006-2008.pdf. Il LEGGIMI dice dove scaricarli.
"""
import pathlib, re, subprocess, sys

QUI = pathlib.Path(__file__).resolve().parent
PAROLA = re.compile(r"[^\W\d_]+")
PAGINA = re.compile(r"^\s*([0-9]+|[ivxlIVXL]+)\s*$")

# piano: (la riga con cui comincia il testo vero, le testatine da togliere)
PIANI = {
    "PSN_1998-2000": ("La salute è un bene fondamentale per la persona",
                      {"Ministero della sanità", "Piano Sanitario Nazionale", "GLI OBIETTIVI DI SALUTE",
                       "LE STRATEGIE PER IL CAMBIAMENTO"}),
    "PSN_2003-2005": ("Il primo Piano Sanitario Nazionale dopo il cambiamento",
                      {"La promozione della salute", "I nuovi scenari e i fondamenti del SSN", "Gli obiettivi strategici"}),
    "PSN_2006-2008": ("1. INTRODUZIONE", set()),
}


def estrai(piano):
    pdf = QUI / "pdf" / f"{piano}.pdf"
    if not pdf.exists():
        sys.exit(f"Non trovo {pdf}: il LEGGIMI dice dove scaricarlo.")
    try:
        testo = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    except FileNotFoundError:
        sys.exit("Non trovo pdftotext: va installato Poppler (si veda il LEGGIMI del capitolo 2).")
    inizio, testatine = PIANI[piano]
    righe = testo.split("\n")
    trovate = [i for i, r in enumerate(righe) if r.strip().startswith(inizio)]
    if not trovate:
        sys.exit(f"{piano}: non trovo la riga «{inizio}». Il PDF è quello giusto?")
    da = trovate[-1]
    tenute = [r for r in righe[da:] if r.strip() not in testatine and not PAGINA.match(r)]
    tolte = len(righe) - da - len(tenute)
    testo = "\n".join(tenute)
    testo = re.sub(r"([a-zàèéìòù])-\n\s*([a-zàèéìòù])", r"\1\2", testo)
    testo = re.sub(r"\n{3,}", "\n\n", testo).strip() + "\n"
    return testo, da, tolte


def main():
    for piano in PIANI:
        testo, da, tolte = estrai(piano)
        (QUI / "testi-psn").mkdir(exist_ok=True)
        (QUI / "testi-psn" / f"{piano}.txt").write_text(testo, encoding="utf-8")
        n = len(PAROLA.findall(testo))
        print(f"{piano}: tolte le prime {da} righe e {tolte} testatine o numeri di pagina; "
              f"{n:,} parole".replace(",", "."))


if __name__ == "__main__":
    main()
