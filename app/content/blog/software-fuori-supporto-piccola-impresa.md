---
slug: software-fuori-supporto-piccola-impresa
title: "Software fuori supporto: cosa rischia una piccola impresa"
description: "Windows 10, Office 2021, SQL Server 2016: quando un programma esce dal supporto le falle note restano aperte. Come accorgertene e cosa fare."
publishedAt: 2026-12-24
lang: it
seriesOrder: 0
image: /images/blog/software-fuori-supporto-piccola-impresa.jpeg
---

In breve: un programma "fuori supporto" continua a funzionare, ma il produttore smette di correggere le vulnerabilità che vengono scoperte. Nel 2026 sono usciti dal supporto prodotti molto diffusi nelle piccole imprese: Windows 10 (dal 14 ottobre 2025, salvo il programma di aggiornamenti estesi), Office 2021 (dal 13 ottobre 2026, senza estensioni) e SQL Server 2016, il database su cui girano molti gestionali installati in ufficio (dal 14 luglio 2026). Secondo l'Agenzia per la Cybersicurezza Nazionale (ACN), nel 2025 l'11% degli eventi cyber gestiti in Italia è partito dallo sfruttamento di vulnerabilità tecniche note. Su un sistema fuori supporto, quelle vulnerabilità non verranno più chiuse.

## Cosa vuol dire, in pratica, "fuori supporto"

Ogni produttore di software pubblica un calendario del ciclo di vita: fino a una certa data rilascia correzioni e aggiornamenti di sicurezza, poi smette. Microsoft, per esempio, spiega che dopo la fine del supporto di Office 2021 non ci saranno più correzioni per le vulnerabilità scoperte, comprese quelle che proteggono da virus e malware, né assistenza tecnica. Le applicazioni "potrebbero continuare a funzionare", ma l'uso può esporre a rischi di sicurezza seri.

Il problema è che nulla cambia sullo schermo. Il computer si accende, il programma si apre, il gestionale stampa le fatture. Per questo la fine del supporto è uno dei rischi più facili da rimandare: non c'è un guasto che costringa a intervenire.

Intanto le vulnerabilità aumentano. Secondo il Threat Landscape 2026 dell'ENISA, l'agenzia europea per la cybersicurezza, nel 2025 sono state censite più di 48.000 nuove vulnerabilità con un identificativo CVE, il 22% in più dell'anno precedente. Quelle che riguardano un prodotto ancora supportato vengono corrette con un aggiornamento. Quelle che riguardano un prodotto fuori supporto restano aperte, e una volta pubblicate sono note anche a chi attacca.

## Le scadenze recenti che toccano una piccola impresa

Non riguarda solo Windows. Dalle pagine ufficiali di Microsoft sul ciclo di vita dei prodotti, le date più rilevanti per un ufficio di poche persone sono queste:

| Prodotto | Fine del supporto | Dove lo trovi di solito |
|---|---|---|
| Windows 10 | 14 ottobre 2025 | PC più vecchi, mai passati a Windows 11 |
| Office 2021 (Word, Outlook e gli altri programmi della suite) | 13 ottobre 2026 | Licenze acquistate "per sempre", senza abbonamento |
| SQL Server 2016 | 14 luglio 2026 | Server in ufficio con il gestionale o la contabilità |
| Windows 11 Home e Pro, versione 24H2 | 13 ottobre 2026 | PC con Windows 11 che non hanno installato la versione successiva |

L'ultima riga sorprende spesso: anche Windows 11 ha versioni che scadono. Un PC con Windows 11 che da tempo non installa gli aggiornamenti di funzionalità può trovarsi fuori supporto senza che nessuno se ne sia accorto. Office 2016 e 2019, invece, non sono più supportati già da prima.

Per Windows 10 esiste un'eccezione a pagamento. Il programma Extended Security Updates per le organizzazioni costa 61 dollari per dispositivo il primo anno, il prezzo raddoppia ogni anno successivo, per un massimo di tre anni, ed è cumulativo: chi si iscrive al secondo anno paga anche il primo. La versione gratuita o da 30 dollari, che Microsoft ha esteso fino al 12 ottobre 2027, è pensata per i dispositivi di uso personale ed esclude quelli gestiti da un'organizzazione o con licenze aziendali.

## Come succede in una piccola impresa

Il caso tipico non è il computer della segreteria, che prima o poi si cambia. Sono le macchine che nessuno tocca perché "funzionano":

- **Il server del gestionale.** È stato installato otto anni fa da un fornitore, con un database che allora era attuale. Il gestionale non è mai stato migrato perché la versione nuova richiedeva un server nuovo, e il server nuovo non è mai stato comprato.
- **Il PC collegato a una macchina.** Un tornio, una stampante di grande formato, uno strumento di misura: il software di controllo gira solo su una vecchia versione di Windows, e quel PC è anche collegato alla rete aziendale per scaricare i file.
- **Il router, il firewall o il NAS.** Il produttore ha smesso di pubblicare aggiornamenti del firmware, ma l'apparecchio resta acceso e raggiungibile da internet. L'ACN segnala che dispositivi di rete, firewall, VPN e strumenti di lavoro remoto concentrano gran parte delle vulnerabilità segnalate.
- **Il sito o il portale.** Una versione vecchia del CMS o del linguaggio su cui gira, che nessuno aggiorna perché il fornitore che l'aveva realizzato non c'è più.

Sugli apparati di rete il tema è preso molto sul serio anche fuori dall'Italia. A febbraio 2026 la CISA, l'agenzia statunitense per la cybersicurezza, ha ordinato alle agenzie federali di censire entro tre mesi i dispositivi di rete fuori supporto e di sostituirli entro un anno, perché non ricevono più correzioni, stanno al confine della rete e sono spesso raggiungibili da internet. La direttiva non riguarda le imprese, ma il ragionamento vale anche per il router di un ufficio.

## I segnali da riconoscere

- Il sistema mostra avvisi di fine supporto, oppure Windows Update non propone più aggiornamenti da mesi.
- Il fornitore del gestionale risponde che "la versione nuova richiede un sistema più recente".
- Nessuno sa dire di che anno è il server o quale versione del database usa il gestionale.
- Il pannello del router o del NAS indica un firmware di diversi anni fa, e sul sito del produttore il modello non compare più tra quelli aggiornati.
- Un programma indispensabile gira solo su un PC preciso, che nessuno vuole toccare.

## Cosa fare in concreto, anche senza spendere

1. **Fai l'inventario.** Un elenco semplice: ogni computer, server e apparato di rete, con sistema operativo e versione, e i programmi principali con la loro versione. Per Windows basta aprire Impostazioni, Sistema, Informazioni. È un lavoro di un pomeriggio.
2. **Segna accanto a ogni voce la data di fine supporto.** I produttori la pubblicano: Microsoft ha pagine dedicate per ogni anno, e lo stesso vale per i principali produttori di router e NAS. Ordina l'elenco per data: in cima trovi le priorità.
3. **Installa gli aggiornamenti disponibili.** Molti PC con Windows 11 sono fuori supporto solo perché non hanno installato la versione successiva, che è gratuita.
4. **Isola quello che non puoi sostituire subito.** Il PC collegato alla macchina di produzione può restare, ma senza posta, senza navigazione e, se possibile, su una parte separata della rete. Meno è raggiungibile, meno è esposto.
5. **Chiedi al fornitore del gestionale un piano scritto.** Quale versione del database usa, fino a quando è supportata, cosa serve per migrare e con quali tempi. Una risposta vaga è già un'informazione.
6. **Metti a bilancio le sostituzioni.** Un PC o un router cambiati a scadenza programmata costano meno di quelli cambiati dopo un incidente, quando servono anche il tecnico, il ripristino dei dati e i giorni di lavoro persi. Su questo punto torna utile avere un backup scollegato e provato, come spiegato nell'articolo su [ransomware e backup](/blog/ransomware-piccola-impresa-backup-ripristino).

## Una data da tenere nel calendario

Il software fuori supporto non è un problema tecnico da delegare e dimenticare: è una scadenza, come quella di un contratto o di una revisione. Per una piccola impresa la parte più utile è sapere quali sistemi ha, fino a quando sono coperti e chi se ne occupa. Quando un gestionale vecchio non si può più aggiornare, la scelta tra migrarlo, sostituirlo con un prodotto pronto o rifarlo su misura va fatta con calma, prima che la scadenza sia passata da mesi. Qualche criterio per impostarla si trova nella pagina sullo [sviluppo di web app e gestionali](/sviluppo-web-app).

## Fonti

- [Microsoft, Fine del supporto per Windows 10, Windows 8.1 e Windows 7](https://www.microsoft.com/it-it/windows/end-of-support)
- [Microsoft, End of support for Office 2021](https://support.microsoft.com/en-us/office/system-requirements/end-of-support-for-office-2021)
- [Microsoft Learn, Ending Support in 2026](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2026)
- [Microsoft Learn, Windows 10 ESU: cost and coverage](https://learn.microsoft.com/en-us/training/modules/understand-esu-program/3-cost-coverage)
- [Relazione ACN 2025, più eventi cyber e meno incidenti: cosa significa davvero per le aziende (Cybersecurity360, 27 maggio 2026)](https://www.cybersecurity360.it/nuove-minacce/relazione-acn-2025-piu-eventi-cyber-e-meno-incidenti-cosa-significa-davvero-per-le-aziende/)
- [ENISA, Exploring the evolution of the cyber threat landscape: Threat Landscape 2026 (22 settembre 2026)](https://www.enisa.europa.eu/news/exploring-the-evolution-of-the-cyber-threat-landscape-how-dependencies-weaken-our-digital-resilience)
- [CISA orders US federal agencies to replace unsupported edge devices (Help Net Security, 6 febbraio 2026)](https://www.helpnetsecurity.com/2026/02/06/cisa-orders-us-federal-agencies-to-replace-unsupported-edge-devices/)
