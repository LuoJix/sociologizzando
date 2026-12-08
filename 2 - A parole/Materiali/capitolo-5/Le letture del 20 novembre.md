# Le letture del 20 novembre 2026

*Le 2.664 occorrenze «da leggere» dei tre piani nazionali (dopo la pulizia degli indici), lette per gruppi di contesto e, per i gruppi piccoli o dubbi, una per una. Ogni decisione è diventata una regola del dizionario: la bozza 3 (353 forme) è la bozza 2 più quello che segue. Le due bozze sono nella cartella `capitolo-4`; i gruppi si ricavano con `concordanze.py`, in questa cartella.*

## Come si è letto

1. Per ogni parola da leggere, le due parole prima e le due dopo, contate in tutti e tre i piani (`concordanze.py`). I contesti che si ripetono sono pochi e grandi: «luoghi di lavoro», «sicurezza sul lavoro», «ambiente e salute», «sicurezza degli ambienti aperti e confinati», «sviluppo sostenibile», «settore alimentare».
2. Per ogni parola si è deciso che cosa vale di norma, guardando i gruppi grandi, e si sono scritte come espressioni a parte le eccezioni.
3. I gruppi piccoli (casa, cibo, movimento, fragile) e i contesti incerti (forza lavoro, mondo del lavoro, fragilità) si sono letti uno per uno nelle concordanze.
4. Si è controllato anche un campione delle forme che si contavano senza leggerle. Anche lì c'erano errori, e sono diventati esclusioni.

## Le decisioni

| Parola | Di norma | Eccezioni | Perché |
|---|---|---|---|
| determinanti, determinante | esclusa | «determinanti ambientali» va all'ambiente | «determinanti di salute» (35 volte) e «fattori di rischio/determinanti» (34, un titolo fisso del piano 2014-2018) comprendono anche gli stili di vita; «determinante» è quasi sempre aggettivo («un ruolo determinante») |
| requisiti | esclusa | | «livelli essenziali», «requisiti igienico-sanitari» |
| casa, case | esclusa | «case particolarmente affollate», «casa, trasporti, tempo libero» (la casa come settore) | quasi sempre incidenti domestici e percorsi casa-scuola |
| cibo | esclusa | «sale nel cibo» va all'alimentazione | mai il cibo come condizione |
| sostenibile, sostenibilità | conta | sostenibilità delle azioni, degli interventi, della prevenzione, dei sistemi, in sanità, economico-organizzativa | di norma sviluppo sostenibile, mobilità sostenibile, eco-compatibilità |
| sostenibili | esclusa | | «programmi sostenibili», «efficaci e sostenibili»: vuol dire fattibili |
| acqua, acque | conta, spostate dalle risorse (P7) all'ambiente (P10) | «accesso all'acqua», «disponibilità di acqua» restano risorse | quasi sempre qualità dell'acqua: acque di balneazione, acqua destinata al consumo umano |
| energia | conta | | elenchi di settori («urbanistica, agricoltura, energia»), produzione di energia |
| vulnerabile, vulnerabili | conta | | «gruppi più vulnerabili», «fasce più vulnerabili» |
| fragile, fragili, fragilità | esclusa | gruppi fragili, gruppi più fragili, fasce più fragili, aree più fragili, a rischio di fragilità | quasi sempre la fragilità dell'anziano o i soggetti fragili da vaccinare |
| lavoro, lavori, lavoratori, lavoratrici | esclusa | | tutti i gruppi grandi sono la prevenzione nei posti di lavoro (sicurezza sul lavoro, datori di lavoro, malattie lavoro-correlate, forza lavoro e mondo del lavoro negli stessi capitoli) |
| ambiente, ambienti, ambientale, ambientali | conta | ambiente formativo, fisico, sociale, favorevole; prevenzione ambientale | di norma ambiente e salute, impatto ambientale, sicurezza degli ambienti aperti e confinati; le eccezioni sono gli ambienti favorevoli di Ottawa (scuola, lavoro) e un termine delle dipendenze |
| comportamento, comportamenti, comportamentale, comportamentali | conta | «comportamentale-organizzativa» | comportamenti favorevoli alla salute, rischi comportamentali in età evolutiva |
| alimentare, alimentari | esclusa | abitudini, offerta, comportamenti, educazione, consumi, stili, disturbi alimentari; regime alimentare (vanno all'alimentazione) | di norma settore alimentare, catena, filiera, tossinfezioni: sicurezza degli alimenti |
| sport, sportivo e forme, movimento | conta | «mezzi in movimento» | attività sportive, opportunità di movimento |
| dipendenza, dipendenze | conta | | prevenzione delle dipendenze, dipendenza da sostanze |

## Le forme «sicure» che non lo erano

Dal campione delle forme che si contavano senza leggerle:

- «clima» nel piano 2014-2018 è il **clima scolastico**: escluso, con «clima organizzativo»;
- «abitazione» è spesso la **civile abitazione** degli incidenti domestici: esclusi civile abitazione, civili abitazioni, sicurezza delle abitazioni, propria abitazione (il divieto di fumo in casa), salute nelle abitazioni (il titolo della legge 493/1999), alloggio e ristorazione (un settore economico);
- «precarie» compare in **condizioni di salute precarie**: esclusa;
- «alloggi precari» veniva contato due volte, nella casa e nel lavoro: ora è una espressione sola, nella casa.

**La lezione per il libro.** Una forma che sembra sicura va comunque controllata su un campione: l'errore più insidioso è quello che non si cerca.

## Quattro scelte da discutere

Sono le decisioni su cui chi legge può più facilmente non essere d'accordo. Ognuna sposta i numeri di una categoria; con il dizionario intero si può cambiarne una e rifare il conto.

1. **I determinanti generici.** «Determinanti di salute» e «determinanti della salute» sono esclusi, perché nei piani comprendono anche gli stili di vita. Contarli fra i prerequisiti generali (P0) cambierebbe molto il piano 2014-2018.
2. **I nomi dei programmi.** «Ambiente e salute», «Ambiente, clima e salute» e «Sicurezza degli ambienti aperti e confinati» sono titoli fissi, ripetuti a ogni scheda. Li ho contati, perché parlano davvero di ambiente; ma pesano per ripetizione, come «equità».
3. **Il lavoro.** Escluse tutte le occorrenze di «lavoro», la categoria P9 conta solo disoccupazione, precarietà e occupazione. È coerente con la definizione (il lavoro come condizione), ma toglie quasi tutto.
4. **La fragilità.** Esclusa quando è la fragilità dell'anziano; contata solo quando è detta di gruppi, fasce o aree.

## Che cosa è cambiato dopo

- La regola di «sostenibilità» si è rovesciata nella bozza 6 (23 novembre 2026): da sola non si conta più, e contano solo gli accostamenti che parlano di ambiente. La storia è nel capitolo 5 e nel foglio `Sostenibilità - 89 righe.xlsx`, in questa cartella.
- Le 2.664 occorrenze sono diventate 2.660 quando gli indirizzi web si sono tolti dal testo (bozza 4, capitolo 2): quattro occorrenze, tre di «lavoro» e una di «vulnerabili», stavano dentro indirizzi web.
