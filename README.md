# Targa Zero

> Nessuna sorpresa per chi guida.

![Targa Zero](docs/design/logo.png)

Scrivi la targa una volta: Targa Zero tiene d'occhio multe e scadenze della tua auto
e ti avvisa in tempo per pagare con lo sconto del 30%.

**Attenzione:** in questa versione le multe arrivano da una **fonte simulata**. Nessun dato reale.

## L'MVP

| 1 · La mia targa | 2 · Avviso multa | 3 · Dettaglio |
|---|---|---|
| ![Benvenuto](docs/design/01-benvenuto.png) | ![Home](docs/design/02-home.png) | ![Dettaglio multa](docs/design/03-dettaglio-multa.png) |

## Come si avvia

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
uvicorn targa_zero.api:app --reload
```

Apri http://localhost:8000/docs

## Come si controlla

```bash
python -m pytest
ruff check .
ruff format --check .
```

## Squadra Curva Est

Asal Motevalli · Raana Mirpanji · Arman Farahmand Gohar · Leonardo Iravani

## Documenti

[L'idea](progetto/IDEA.md) · [API](docs/api.md) · [Glossario](docs/glossario.md) · [Come contribuire](CONTRIBUTING.md)

## Pitch e design

[Presentazione](pitch/presentazione.pdf) · [Versione offline](pitch/presentazione-offline.html) · [Testo del pitch](pitch/testo-del-pitch.md) · [Tre schermate A4](pitch/tre-schermate-A4.pdf) · [Schermate Figma](docs/design/figma)
