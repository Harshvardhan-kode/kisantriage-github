# KisanTriage — Guided Crop Triage & Farmer Intake Assistant

**Live Prototype:** https://kisantriage-github-1.onrender.com *(no login required)*  
**GitHub Repository:** https://github.com/Harshvardhan-kode/kisantriage-github

---

## What It Does
KisanTriage is a safety-first, guided crop triage web application and deterministic intake engine designed for smallholder farmers (piloted for Rangareddy, Telangana). Instead of guessing a diagnosis from a single photo, it walks farmers through:
1. **Informed Consent & Language Selection** (English, Hindi, Telugu, Tamil UI scaffold)
2. **Crop Selection & Mandatory Readback Confirmation** (10 supported crops + "Other")
3. **Voice-Assisted Crop Input** (*Talk instead* microphone button powered by ElevenLabs Speech-to-Text via a secure backend proxy)
4. **Growth Stage & Guided Photo Capture** (client-side compression with explicit quality/timeout handling)
5. **General Field Observations** (non-diagnostic questions while analysis runs)
6. **Live Local Weather & Scheme Navigation** (7-day Open-Meteo forecast + PM-KISAN & PMFBY loss-reporting window helper)
7. **Transparent "Glass Box" Presenter Mode** (shows live state, API logs, and explicit "not connected" boundaries)

> **Safety Boundary:** KisanTriage is a triage and intake prototype, **not** an automated diagnostic or pesticide-prescribing tool. When uncertain or uncalibrated, it explicitly declines to guess and prepares a structured summary for a human agricultural extension officer or Krishi Vigyan Kendra (KVK).

---

## Domain
- **AgriTech / Digital Public Infrastructure / Responsible AI for Smallholder Agriculture**
- Target pilot geography: Rangareddy District, Telangana, India.

---

## How to Run Locally

### 1. Backend API (Python 3 — Standard Library Only)
```sh
python backend/server.py
```
- Runs on `http://localhost:8001` (or the `PORT` environment variable in cloud deployments).
- Health check: `GET http://localhost:8001/api/health` → `{"status": "ok", "mode": "demo"}`
- Optional Voice Transcription: set `ELEVENLABS_API_KEY` in your environment to enable `POST /api/voice`.

### 2. Frontend Web App (`apps/web`)
```sh
cd apps/web
npm install
npm run dev
```
- Runs on `http://localhost:5173` and proxies `/api` to `http://127.0.0.1:8001`.
- Or serve the pre-built static demo in `docs/` using Python:
  ```sh
  python -m http.server 8000 --directory docs
  ```

---

## How to Run the Tests

### Automated Unit Tests
```sh
python -m unittest discover -s tests -v
```
All **7 unit tests** in `tests/test_engine.py` pass:
- `test_consent_declined` — verifies sessions stop safely if consent is declined
- `test_context_validation` — validates crop stage and context inputs
- `test_crop_readback_and_rejection` — enforces mandatory crop confirmation before advancing
- `test_full_journey_never_diagnoses` — guarantees the state machine never outputs an unverified diagnosis
- `test_invalid_answers_do_not_advance` — prevents invalid state transitions
- `test_invalid_observation` — rejects malformed observation payloads
- `test_unsupported_language` — handles unsupported language codes gracefully

---

## Team Members
- **[Your Name]** — [Your Role, e.g., Product, Full-Stack & Deployment]
- **[Teammate Name, if any]** — [Role]

---

## AI Tools Used
### In the Product
- **ElevenLabs Speech-to-Text (`scribe_v1`)** — Powers the *Talk instead* voice crop-selection flow via a secure backend proxy (`/api/voice`), keeping API credentials off the client.

### While Building the Product
- **Antigravity / Gemini** — Used for code refactoring, adding the `/api/voice` backend proxy and CORS support, packaging the repository for cloud deployment, and drafting documentation.
