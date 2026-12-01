# Targa Zero · Scheda di progetto

> **Nessuna sorpresa per chi guida.**

Squadra **Curva Est** · Corso Horizon · Lezione speciale "Dal corso al lavoro"

---

## 1. Chi e cosa

**Nome:** Targa Zero
*Targa* è l'unica cosa che l'utente scrive; *Zero* sta per zero sorprese.

**Chi la fa:** la squadra **Curva Est**

| Persona | Ruolo nel progetto | Nel pitch |
|---|---|---|
| Asal Motevalli | Prodotto e pitch: priorità, scheda, interviste agli automobilisti | le persone e la soluzione |
| Raana Mirpanji | UX/UI e marchio: schermate Figma, logo, front end | la demo e il marchio |
| Arman Farahmand Gohar | Backend: dominio, servizi, API FastAPI, test | come funziona, privacy, modello di business |
| Leonardo Iravani | Dati e integrazioni: persistenza, fonte delle multe, controllo giornaliero, repository | apertura, problema, piano, chiusura |

**La frase dell'app:**

> **Scrivi la targa una volta: Targa Zero tiene d'occhio multe e scadenze della tua auto e ti avvisa in tempo per pagare con lo sconto del 30%.**

---

## 2. Problema e persone

### Cosa non va oggi

- Se la multa non ti viene consegnata sul posto (autovelox, ZTL, sosta), il verbale può arrivare **fino a 90 giorni dopo** l'infrazione.
- Dal giorno della notifica hai **solo 5 giorni** per pagare con lo **sconto del 30%** (art. 202 del Codice della Strada). Dopo paghi l'importo pieno, entro 60 giorni. Dopo ancora, l'importo aumenta.
- La notifica arriva per raccomandata (spesso in giacenza alla posta), per PEC o in app IO. Basta non vederla in tempo per perdere lo sconto.
- Le altre scadenze dell'auto (assicurazione, revisione, bollo) stanno in posti diversi, su carta o nella memoria.
- App IO consegna le notifiche ufficiali, ma è una casella generica della Pubblica Amministrazione. Non ti dice quanti giorni restano per lo sconto e non offre una vista per la famiglia o per una piccola flotta.

**In una riga:** le multe e le scadenze dell'auto arrivano tardi, sparse e a sorpresa. E le sorprese costano.

### Una persona vera

Un nostro amico ha una macchina in Italia e **non sa mai se ha preso una multa**. Il verbale gli arriva a casa mesi dopo. Quando lo apre, lo sconto è già perso e la sorpresa è sempre spiacevole. Da qui è nata l'idea.

### Per chi è (personas)

| Persona | Auto | Cosa le serve | Priorità |
|---|---|---|---|
| **Marco Ferri**, 34 anni, impiegato, Torino | 1 (Fiat Panda) | sapere subito della multa e pagare con lo sconto | **utente principale dell'MVP** |
| **Lucia Bianchi**, 52 anni, insegnante, Milano | 3 in famiglia (il figlio è neopatentato) | tenere d'occhio multe e scadenze di tutta la famiglia | dopo (gruppi) |
| **Sofia Romano**, 23 anni, studentessa, Bologna | 1 auto usata | evitare le ZTL e spendere poco | dopo (versione gratuita, ZTL) |
| **Giorgio Esposito**, 45 anni, impresa edile, Napoli | 7 veicoli | sapere quale autista ha preso la multa | poi (piano aziende) |
| **Antonio Russo**, 71 anni, pensionato, Bari | 1 | testo grande, pochi passaggi; la figlia lo aiuta | requisito di accessibilità |

*Le personas sono profili costruiti da noi, non interviste. Il prossimo passo è parlare con 10 automobilisti veri.*

### Qualche numero (con fonte)

- In Italia circolano circa **41,3 milioni** di autovetture (ACI, Annuario 2025).
- Le patenti attive sono quasi **40 milioni** (dati MIT).
- Nel 2024 i Comuni hanno incassato circa **1,98 miliardi di euro** di multe stradali (Codacons su dati SIOPE).

---

## 3. Le funzioni

### Tre adesso (MVP, 3 settimane)

| # | Funzione | Cosa fa | Schermata |
|---|---|---|---|
| 1 | **La mia targa** | Scrivi la targa (formato AA 123 BB, controllato mentre scrivi) e hai subito la scheda della tua auto. | 01 Benvenuto |
| 2 | **Avviso multa con conto alla rovescia** | Quando arriva una multa per la tua targa, ricevi un avviso. Nel dettaglio vedi l'importo con lo sconto (€ 29,40 invece di € 42,00), quanti giorni restano, la linea del tempo e tre scelte: **Paga**, **Contesta**, **Ho già pagato**. | 02 Home, 03 Dettaglio multa |
| 3 | **Scadenze dell'auto** | Assicurazione, revisione e bollo in un unico elenco, ordinato per urgenza, con un promemoria qualche giorno prima. | 02 Home |

**Da dove arrivano le multe nell'MVP.** In Italia non esiste un archivio pubblico delle multe "per targa": ogni canale ufficiale (SEND/app IO, portali dei Comuni, portale della Polizia di Stato) richiede l'identità del proprietario con SPID o CIE. Per questo:

- il controllo giornaliero gira su una **fonte simulata**, dietro un'interfaccia (`FineSource`) pronta per una fonte vera;
- l'utente può **aggiungere la multa dal verbale** (pochi campi o una foto) e l'app calcola subito sconto e scadenze;
- l'app **non sostituisce il verbale**: mostra sempre "controlla il verbale ufficiale".

### Il resto, dopo

| Quando | Funzione | Per chi |
|---|---|---|
| **Dopo** | Più veicoli ("Le mie auto") | Lucia, Giorgio |
| **Dopo** | Gruppi: famiglia e amici vedono auto, multe e scadenze (ognuno accetta l'invito) | Lucia, Antonio |
| **Dopo** | Manutenzione: olio, freni, gomme | Sofia, Marco |
| **Dopo** | Attivazione guidata di SEND in app IO, così la notifica ufficiale arriva sul telefono | tutti |
| **Dopo** | Avvisi ZTL (una città pilota) | Sofia |
| **Poi** | Patente e punti | neopatentati |
| **Poi** | Officine vicine e ricambi giusti | tutti |
| **Poi** | Piano aziende e flotte, con delega su SEND | Giorgio |
| **Poi** | Pagamento in app tramite pagoPA, partner (assicurazioni, Comuni) | tutti |

---

## 4. Schermate, dati, endpoint *(bozza)*

- **Schermate:** 01 Benvenuto · 02 Home · 03 Dettaglio multa (vedi i tre fogli A4 e il prototipo Figma).
- **Classi:** `Plate` (targa), `Vehicle` (veicolo), `Fine` (multa), `Deadline` (scadenza), `Notification` (avviso), `User`.
- **Indirizzi principali:** `POST /vehicles` · `GET /fines` · `GET /fines/{id}` · `POST /fines/{id}/payment` · `POST /checks` · `GET /deadlines`.

## 5. Il piano *(bozza)*

- **Settimana 1:** dominio e persistenza (targa, multa, regole dello sconto, file JSON), con i test.
- **Settimana 2:** API FastAPI e schermate 01 e 02.
- **Settimana 3:** schermata 03, avvisi, prove della demo.
- **Rischi:** fonte delle multe (simulata), regole di legge (da verificare sul verbale), privacy (la targa è un dato personale).

## 6. Il pitch *(bozza)*

- **Prima frase:** "Alzi la mano chi ha preso una multa… e l'ha scoperta solo mesi dopo."
- **Cosa mostriamo:** il prototipo Figma: targa → avviso → Home → Dettaglio multa → Paga → Multa pagata.

---

**Fonti:** art. 201–204-bis del Codice della Strada (normattiva.it) · notifichedigitali.it (SEND) · ACI, Annuario statistico 2025 · MIT · Codacons/SIOPE (gennaio 2026).
