# 🎙️ Code Bol — Bol ke seekho. Speak it. Code it.

A voice-first prototype for Tier-2/3 engineering students in India: **speak a programming
problem in Hindi / Hinglish, get working Python code, explained line by line in your own language.**

Built for **Scaler x Wispr Flow — Round 2** (Build for Bharat). One core flow, end to end.
Not a full product — one flow that works.

Team “The Traingle”: **Bhaumik Bisht, Shivani, Vinit**.

## The core flow

1. **Bolo** — tap the mic and speak your problem in Hindi/Hinglish
   (Web Speech API, works best in Chrome). Or type it, or tap an example chip.
2. **Transcript** — what you said appears on screen.
3. **Code** — the backend asks Gemini for working Python code…
4. **Samjho** — …and a one-line Hinglish explanation for **every line** of code.
   Copy the code, or press 🔊 to hear the explanation read aloud.

## Demo mode — works with ZERO secrets

If no `GEMINI_API_KEY` is configured, the backend answers from high-quality
canned responses for the example problems, and clearly says so (“Demo mode”).
The app starts and fully works without any key — this is deliberate, so anyone
(judges included) can try the whole flow in seconds.

With a key set, the backend calls Gemini (default model `gemini-2.5-flash`)
for any problem, and falls back to demo mode if Gemini is unreachable.

## Quick start (Docker — one command)

```bash
docker compose up --build
```

- App: http://localhost:3000
- API: http://localhost:8000/api/health

For live Gemini answers, set the key first:

```bash
cp .env.example .env   # then put your key in .env
docker compose up --build
```

## Local development

Backend (Python 3.12):

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Frontend (Node 20+):

```bash
cd frontend
npm install
npm run dev        # http://localhost:5173 (proxies /api to :8000)
npm run build      # production build
```

Environment variables (backend):

| Variable         | Default           | Meaning                                        |
| ---------------- | ----------------- | ---------------------------------------------- |
| `GEMINI_API_KEY` | _(empty)_         | Gemini API key. Empty = demo mode.             |
| `GEMINI_MODEL`   | `gemini-2.5-flash`| Model used in live mode.                       |
| `PORT`           | `8000`            | Backend port.                                  |

## Project structure

```
code-bol/
├── backend/            # FastAPI: /api/health, /api/examples, /api/solve
│   ├── main.py         # app + endpoints
│   ├── demo.py         # canned demo-mode answers (3 examples + fallback)
│   ├── gemini.py       # Gemini REST client (live mode)
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/           # React + Vite: mic, transcript, code, explanation
│   ├── src/App.jsx
│   ├── nginx.conf      # serves the build, proxies /api to the backend
│   └── Dockerfile
├── pitch-deck/         # Code-Bol-Pitch-Deck.pdf + generate_deck.py
├── docs/
│   └── demo-script.md  # 3-minute demo video script + shot list
├── docker-compose.yml
├── .env.example
└── README.md
```

## API

- `GET /api/health` → `{"status": "ok", "gemini": false, "mode": "demo"}`
- `GET /api/examples` → the 3 example problems
- `POST /api/solve` `{ "problem": "..." }` →
  `{ "problem", "code", "explanation": [{ "line", "text" }], "mode": "live"|"demo", "note"? }`

## What it depends on

- **Gemini API** (live mode only) — code generation + Hinglish explanations.
- **Web Speech API** in Chrome — voice input; needs a mic + internet.
- **Internet** — the app runs in the browser, nothing to install.

## License

MIT — see [LICENSE](LICENSE).
