# Targa Zero · Testo del pitch

## 1. Leonardo · 25 secondi (0:00 – 0:25)

Buongiorno a tutti. Siamo Curva Est: Asal, Raana, Arman e io, Leonardo.

Oggi vi presentiamo Targa Zero, un’app per chi ha la macchina in Italia.

Il nostro slogan è semplice: nessuna sorpresa per chi guida.

Ma prima, una domanda per voi.

## 2. Leonardo · 30 secondi (0:25 – 0:55)

(Alzate anche voi la mano. Aspettate 2 secondi e contate le mani.)

Alzi la mano chi ha preso una multa… e l’ha scoperta solo mesi dopo.

Vedo tante mani. Anche un nostro amico. Ha la macchina in Italia e non sa mai se ha preso una multa.

La multa gli arriva a casa dopo mesi. E quando arriva, è già troppo tardi per lo sconto.

## 3. Leonardo · 45 secondi (0:55 – 1:40)

Ecco come funziona una multa in Italia.

Giorno zero: l’infrazione. Per esempio una sosta vietata o una ZTL.

Se la multa non ti viene data sul posto, la notifica può arrivare fino a 90 giorni dopo. Per raccomandata, per PEC o in app IO.

Da quel momento hai solo 5 giorni per pagare con lo sconto del 30%.

Dopo paghi l’importo pieno, entro 60 giorni. Dopo ancora, l’importo aumenta.

Un esempio: una multa da 42 euro. Con lo sconto paghi 29 euro e 40. Sono 12 euro e 60 in meno.

Il problema è che molte persone non vedono la notifica in tempo.

(Passaggio) Ma non è solo il problema del nostro amico. Asal vi presenta chi vive questo problema ogni giorno.

## 4. Asal · 40 secondi (1:40 – 2:20)

Grazie Leonardo. Abbiamo costruito cinque personas, cinque tipi di automobilisti.

Marco, 34 anni, di Torino: una macchina sola. Vuole sapere subito della multa e risparmiare. È il nostro utente principale.

Lucia, 52 anni, di Milano: tre auto in famiglia e un figlio neopatentato. Vuole controllare tutta la famiglia.

Giorgio ha un’impresa edile con sette veicoli. Sofia è una studentessa a Bologna, con un’auto usata e tante ZTL. Antonio ha 71 anni: gli servono testi grandi, e la figlia lo aiuta.

Attenzione: sono profili costruiti da noi, non interviste. Il prossimo passo è parlare con dieci automobilisti veri.

## 5. Asal · 40 secondi (2:20 – 3:00)

La nostra soluzione è Targa Zero. Scrivi la targa una volta, e al resto pensiamo noi.

Nella prima versione facciamo solo tre cose, ma bene.

Uno: la mia targa. Scrivi la targa e hai subito la scheda della tua auto.

Due: l’avviso multa con il conto alla rovescia. Vedi quanto paghi con lo sconto e quanti giorni ti restano.

Tre: le scadenze dell’auto. Assicurazione, revisione e bollo, in un posto solo.

## 6. Asal · 40 secondi (3:00 – 3:40)

Ecco il momento più importante. Arriva una notifica: "Nuova multa per AB 123 CD. Paga entro 5 giorni e risparmi il 30%."

Nella Home vedi la multa in arancione: 29 euro e 40 invece di 42. E sotto, ancora 3 giorni di sconto.

Nel dettaglio trovi tutto: cosa è successo, dove, quando, e tre scelte chiare: Paga, Contesta, Ho già pagato.

(Passaggio) Basta parole: Raana vi mostra l’app.

## 7. Raana · 80 secondi (3:40 – 5:00)

(Apri il prototipo Figma a schermo intero. Se dopo 20 secondi non funziona, resta su questa slide e racconta le 4 schermate.)

Questo è il nostro prototipo in Figma.

Uno: scrivo la targa, AB 123 CD, e tocco "Controlla la mia auto".

Due: arriva l’avviso. Nella Home vedo la mia Fiat Panda, controllata oggi, e una nuova multa: 29 euro e 40 invece di 42.

Tre: apro il dettaglio. Divieto di sosta, via Roma 12, Torino. Lo sconto finisce tra 3 giorni. C’è anche la linea del tempo.

Quattro: tocco Paga. L’app mi chiede di confermare: non paghiamo mai senza la tua conferma. Confermo… e la multa è pagata. Ho risparmiato 12 euro e 60.

Dieci secondi. Sconto salvato.

## 8. Raana · 30 secondi (5:00 – 5:30)

Due parole sul marchio. Il logo è una piccola targa italiana, con la banda laterale.

Sulla targa c’è uno zero: zero sorprese. E dentro lo zero c’è un check arancione: tutto sotto controllo.

I colori sono due: blu notte e arancio Zero. L’icona arancione si riconosce subito tra le notifiche del telefono.

## 9. Raana · 35 secondi (5:30 – 6:05)

In Figma abbiamo disegnato molto di più delle tre funzioni. Ma per l’MVP facciamo solo le tre funzioni a sinistra.

Dopo arrivano i gruppi: la famiglia vede le auto e le multe di tutti, come Lucia con suo figlio. Poi più auto per persona, gli avvisi ZTL per chi vive in città come Sofia, e la manutenzione.

E poi, più avanti: patente e punti, officine vicine, le flotte per aziende come quella di Giorgio, e il pagamento direttamente nell’app con pagoPA.

(Passaggio) Ma c’è una domanda importante: app IO non fa già questo? Arman.

## 10. Arman · 35 secondi (6:05 – 6:40)

Grazie Raana. App IO e SEND esistono già, ed è una buona notizia: le notifiche digitali delle multe ci sono.

Ma app IO è una casella generica: ti consegna la multa, però non ti dice quanti giorni restano per lo sconto. Non ha una vista per la famiglia o per più auto. E i portali dei Comuni funzionano solo per un Comune.

Per questo diciamo: app IO ti avvisa, Targa Zero ti organizza. Non vogliamo sostituire app IO: lavoriamo sopra i canali ufficiali.

## 11. Arman · 40 secondi (6:40 – 7:20)

Come funziona dentro? Usiamo proprio i livelli che abbiamo studiato nel corso.

In alto le schermate, poi l’API con FastAPI e Pydantic. Sotto ci sono i servizi: lo sconto del 30%, le scadenze, il controllo giornaliero. Poi il dominio: targa, multa, veicolo, scadenza. In fondo i dati, prima in file JSON e poi in SQLite.

A destra c’è la fonte delle multe. È un’interfaccia: oggi la colleghiamo a una fonte simulata, domani a una fonte vera, come SEND con la delega dell’utente. Il resto dell’app non cambia.

Le regole dello sconto sono già scritte in Python e testate con pytest.

## 12. Arman · 35 secondi (7:20 – 7:55)

Vogliamo essere onesti su tre cose.

Primo: oggi in Italia non esiste un archivio pubblico delle multe per targa. Ogni canale ufficiale chiede SPID o CIE. Per questo nel prototipo i dati sono simulati.

Secondo: la targa è un dato personale. Quindi solo le tue auto, con il tuo consenso, e puoi cancellare tutto quando vuoi.

Terzo: l’app non sostituisce il verbale ufficiale.

In una frase: non spiamo le targhe. La multa arriva dai canali ufficiali, Targa Zero conta i giorni per te.

## 13. Arman · 30 secondi (7:55 – 8:25)

Il modello è semplice. La base è gratis: una macchina, avvisi multe e scadenze. L’avviso multa resta sempre gratis, perché è la cosa che crea fiducia.

Premium è per chi ha più auto o vuole il gruppo famiglia. Pensiamo a circa 3 euro al mese, ma è un’ipotesi da testare.

In futuro, i partner: le aziende con flotte, come Giorgio, le assicurazioni e i Comuni.

(Passaggio) Questo è il presente. Leonardo vi racconta il piano.

## 14. Leonardo · 35 secondi (8:25 – 9:00)

Il nostro piano è di tre settimane.

Settimana uno: il dominio e i dati. La targa, la multa, le regole dello sconto, tutto con i test.

Settimana due: l’API con FastAPI e le prime due schermate, Benvenuto e Home.

Settimana tre: il dettaglio della multa, gli avvisi, e tante prove della demo.

I rischi: la fonte delle multe, che per ora è simulata; le regole di legge, che controlliamo con i test e con la frase "controlla il verbale"; e gli utenti veri, che vogliamo intervistare. Il repository su GitHub è già pronto.

## 15. Leonardo · 20 secondi (9:00 – 9:20)

Per chiudere: oggi il nostro amico apre la posta con un po’ di paura.

Con Targa Zero riceve un avviso in tempo, vede quanti giorni restano e paga con lo sconto.

Targa Zero: nessuna sorpresa per chi guida. Grazie! Avete domande?

---

Totale: 9:20 · Leonardo 2:35 · Asal 2:00 · Raana 2:25 · Arman 2:20
