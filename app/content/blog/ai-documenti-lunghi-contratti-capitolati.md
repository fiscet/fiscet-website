---
slug: ai-documenti-lunghi-contratti-capitolati
title: "Documenti lunghi e AI: perché si perde il centro del testo"
description: "Gli assistenti AI leggono peggio il centro di un documento lungo. Cosa dicono le ricerche e come usarli su contratti e capitolati senza perdere clausole."
publishedAt: 2026-12-22
lang: it
seriesOrder: 0
image: /images/blog/ai-documenti-lunghi-contratti-capitolati.jpeg
---

In breve: un assistente AI non legge un documento lungo con la stessa attenzione dall'inizio alla fine. Le ricerche mostrano che trova meglio le informazioni all'inizio e alla fine del testo, e peggio quelle in mezzo, e che le prestazioni calano man mano che il testo si allunga. Per una piccola impresa che chiede all'AI di riassumere un contratto, un capitolato o un bando, la conseguenza pratica è che la clausola importante a pagina 14 è proprio quella che rischia di sparire dal riassunto.

È un tema che riguarda molte aziende. Secondo l'ISTAT (Imprese e ICT, dicembre 2026), nel 2026 il 29,5% delle imprese con almeno 10 addetti ha usato l'intelligenza artificiale, contro il 16,4% del 2025. Tra le piccole imprese, da 10 a 49 addetti, la quota è del 26,8%. E tra le imprese che usano l'AI, l'81,4% la impiega per estrarre informazioni da documenti di testo: è di gran lunga l'uso più diffuso.

## Cosa hanno misurato i ricercatori

Uno studio noto su questo tema si intitola "Lost in the Middle" (perso nel mezzo). L'hanno firmato ricercatori di Stanford, UC Berkeley e Samaya AI, ed è stato pubblicato nel 2024 sulla rivista Transactions of the Association for Computational Linguistics.

Il test era semplice: al modello venivano dati 20 documenti, di cui uno solo conteneva la risposta a una domanda, e si spostava quel documento in posizioni diverse. Con GPT-3.5-Turbo, quando il documento giusto era il primo, le risposte corrette erano il 75,8%. Quando era verso il centro, scendevano al 53,8%. Il dato più curioso è un altro: rispondendo senza alcun documento, solo con quello che "sapeva", lo stesso modello arrivava al 56,1%. In altre parole, con l'informazione giusta nascosta in mezzo al testo, il modello rispondeva peggio che senza testo.

I modelli del 2023 non sono quelli di oggi, e da allora sono migliorati. Ma il problema non è scomparso. Uno studio più recente, chiamato NoLiMa, condotto da ricercatori dell'Università LMU di Monaco e di Adobe Research e presentato alla conferenza ICML nel 2025, ha provato 13 modelli che dichiarano di gestire testi lunghissimi. Con testi brevi andavano quasi tutti molto bene. Allungando il testo a circa 32.000 token (l'unità con cui i modelli misurano il testo), 11 modelli su 13 scendevano sotto la metà del loro risultato iniziale. Anche GPT-4o passava dal 99,3% al 69,7%.

C'è un dettaglio di NoLiMa che conta molto nel lavoro d'ufficio: il test era costruito in modo che la domanda e il passaggio con la risposta usassero parole diverse. È la situazione più comune nella realtà. Chiedi "ci sono penali per i ritardi?" e il contratto scrive "in caso di mancato rispetto dei termini di consegna, il committente tratterrà una somma pari a...". Il modello deve capire il collegamento, non trovare la parola.

## Come succede in una piccola impresa

Qualche situazione tipica:

- un'impresa edile riceve un capitolato di 60 pagine e chiede all'assistente un riepilogo di tempi, penali e garanzie; il riepilogo è ordinato e convincente, ma manca la cauzione definitiva, descritta in un articolo a metà documento;
- un'azienda di servizi carica le condizioni generali di un nuovo fornitore e chiede se ci sono rinnovi automatici; la risposta è no, ma la clausola c'è, in un allegato centrale;
- chi prepara la domanda per un bando chiede l'elenco dei documenti da presentare e ottiene una lista quasi completa, senza la dichiarazione richiesta in una sezione intermedia.

Il punto comune è che l'errore non si vede. Un riassunto incompleto non segnala di essere incompleto: si legge bene, e proprio per questo passa. È lo stesso meccanismo descritto nell'articolo su [come verificare le risposte dell'AI prima di usarle](/blog/verificare-risposte-assistente-ai).

## I segnali da riconoscere

Alcuni indizi suggeriscono che la risposta va controllata con più attenzione:

- il documento è lungo, oppure ne hai caricati diversi insieme;
- il riassunto cita soprattutto cose dell'introduzione e delle ultime pagine;
- la risposta è un "no" netto a una domanda su un obbligo o una condizione: l'assenza di una clausola è la cosa più difficile da dimostrare;
- la risposta non indica in quale articolo o pagina si trova l'informazione.

## Cosa fare in concreto

Non servono strumenti nuovi né spese. Servono alcune abitudini.

1. **Metti il documento prima e la domanda dopo.** La documentazione di Anthropic sull'uso di testi lunghi consiglia di inserire i documenti in cima alla richiesta e di scrivere la domanda e le istruzioni alla fine. Secondo i test del fornitore, la qualità delle risposte può migliorare fino al 30%, soprattutto con più documenti insieme.
2. **Chiedi prima le citazioni, poi la risposta.** La stessa documentazione suggerisce di chiedere al modello di riportare prima, parola per parola, i passaggi rilevanti, e solo dopo di rispondere. Per te ha un vantaggio in più: ogni citazione si può cercare nel documento originale e controllare in pochi secondi.
3. **Dividi i documenti lunghi.** Un capitolato si può analizzare per sezioni: prima gli articoli su tempi e penali, poi quelli su pagamenti e garanzie. Testi più brevi riducono il problema misurato dalle ricerche.
4. **Fai domande precise, non solo "riassumi".** "Elenca tutte le scadenze con la pagina in cui compaiono" funziona meglio di un riassunto generico. Come scrivere richieste efficaci è spiegato nell'articolo su [come scrivere le richieste a un assistente AI](/blog/come-scrivere-richieste-assistente-ai).
5. **Usa la ricerca nel testo per le parole chiave.** Per sapere se un contratto parla di penali, recesso o rinnovo, la funzione di ricerca del lettore PDF è più affidabile di qualunque assistente: cerca "penal", "recesso", "rinnov", "cauzione". È un caso in cui l'AI non serve.
6. **Controlla tu le parti che costano.** Importi, penali, scadenze, garanzie, recesso e foro competente vanno letti nell'originale da chi firma. L'AI può aiutarti a trovarli più in fretta, non sostituire la lettura.

Vale anche la regola già nota sui dati: se il documento contiene dati personali di clienti o dipendenti, o condizioni riservate, va caricato solo in strumenti che l'azienda ha scelto e configurato per questo uso.

## Dove l'AI aiuta davvero

Niente di tutto questo vuol dire che l'AI sia inutile sui documenti. Su testi brevi, o su domande mirate con la risposta da verificare, fa risparmiare tempo vero: trovare un articolo, confrontare due versioni di una clausola, tradurre una sezione, preparare una prima bozza di risposta a un fornitore. Il limite è nel compito "leggi tutto e dimmi cosa conta" su documenti lunghi, che è proprio quello che si è più tentati di delegare.

Per una piccola impresa la scelta utile è dividere il lavoro: l'AI accorcia la ricerca dentro il testo, una persona legge le clausole che hanno un costo. Chi lavora spesso con gli stessi tipi di documenti, come offerte, ordini o contratti ricorrenti, ha anche un'altra strada: tenere le informazioni importanti in campi strutturati, dove scadenze e condizioni non devono essere ritrovate ogni volta in fondo a un PDF.

## Fonti

- [ISTAT: Imprese e ICT, anno 2026, comunicato del 15 dicembre 2026](https://www.istat.it/comunicato-stampa/imprese-e-ict-anno-2026/)
- [ISTAT: Imprese e ICT, anno 2026, Statistica report (PDF)](https://www.istat.it/wp-content/uploads/2026/12/Statreport_ICT2026.pdf)
- [Liu e altri: Lost in the Middle: How Language Models Use Long Contexts, Transactions of the ACL, 2024](https://aclanthology.org/2024.tacl-1.9/)
- [Liu e altri: Lost in the Middle, versione integrale con tabelle (arXiv)](https://arxiv.org/abs/2307.03172v3)
- [Modarressi e altri: NoLiMa: Long-Context Evaluation Beyond Literal Matching, ICML 2025](https://proceedings.mlr.press/v267/modarressi25a.html)
- [Anthropic: Long context prompting tips, documentazione ufficiale](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/long-context-tips)
