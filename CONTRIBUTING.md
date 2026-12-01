# Come contribuire a Targa Zero

## Il flusso
1. Prendi una Issue (o creane una) e assegnala a te.
2. Crea un ramo da `main` aggiornato:
   `git switch main && git pull && git switch -c feat/12-validazione-targa`
   Prefissi: `feat/`, `fix/`, `docs/`, `test/`.
3. Lavora a piccoli passi: un test, il codice, un commit.
   Messaggi al presente: `Aggiungi il calcolo dello sconto`.
4. Prima di aprire la Pull Request: `python -m pytest` · `ruff check .` · `ruff format --check .`
5. Apri una Pull Request verso `main` e collega la Issue (`Chiude #12`).
6. Serve almeno **una revisione** di un compagno, che prova il codice e non solo lo legge.
7. Merge con *Squash and merge*, poi cancella il ramo.

## Regole
- `main` è sempre verde: niente push diretti.
- Codice in inglese (PEP 8, type hints), commenti e documentazione in italiano.
- I soldi sono `Decimal`, mai `float`. La data di oggi arriva da fuori, mai da `date.today()` nel dominio.
- Il livello API non importa repository o fonti concrete.
- Nessun dato reale (targhe, nomi) nel repository: solo dati finti in `data/demo_fines.json`.
- Ognuno deve saper spiegare ogni riga che consegna.

## Definizione di "fatto"
Test scritti e verdi · ruff pulito · PR revisionata · README e docs aggiornati se serve.
