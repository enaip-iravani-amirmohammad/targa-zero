# API

Prefisso: `/api/v1`. Tutto in JSON.

| Metodo e indirizzo | A cosa serve | Schermata | Stato |
|---|---|---|---|
| `GET /health` | l'app è viva? | | fatto |
| `GET /plates/validate?plate=` | controlla la targa mentre si scrive | 01 Benvenuto | fatto |
| `POST /vehicles` | registra una targa | 01 Benvenuto | da fare |
| `GET /vehicles` | le mie auto | 02 Home | da fare |
| `GET /fines` | le multe aperte | 02 Home | da fare |
| `GET /fines/{id}` | il dettaglio di una multa | 03 Dettaglio multa | da fare |
| `POST /fines/{id}/payment` | "Ho già pagato" | 03 Dettaglio multa | da fare |
| `POST /checks` | avvia il controllo adesso | 02 Home | da fare |
| `GET /deadlines` | assicurazione, revisione, bollo | 02 Home | da fare |
