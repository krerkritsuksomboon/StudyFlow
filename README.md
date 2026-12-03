# StudyFlow

An AI-powered learning workspace that turns text, documents and topics into personalized summaries, explanations, quizzes and flashcards.

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
```

Edit `.env` locally with your own OpenAI API key and a strong demo access code. Never commit it, share it in recordings, or send confidential materials to the AI service. `OPENAI_MODEL` is configurable; verify model availability for your API account.

```bash
python app.py
```

Open http://127.0.0.1:5000. The interface and document import work without an API key; AI generation requires valid server-side configuration. PDF extraction supports text-based PDFs, not OCR. Browser storage is device-specific and unencrypted. Use only non-confidential study materials; deleting a lesson removes its local contents. Clearing browser data removes all lessons.

## Testing

```bash
python -m pytest -q
node --check static/app.js
```

The tests mock the AI provider, so they do not consume API credit. All 17 tests passed. Live AI generation was also confirmed locally and on the deployed application.

## Architecture

Browser (HTML/CSS/JavaScript and localStorage) → Flask backend → OpenAI Responses API. The server extracts PDF/TXT text and validates inputs and AI JSON output. Secrets stay server-side; the demo access code stays in the browser's current password field only. One backend process provides an in-memory global rate limit of five calls/minute and 30/hour; limits reset on restart. HTTPS is required before sharing access codes remotely. This is a bounded educational demo, not a production multi-tenant service.

## API

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Workspace |
| `/health` | GET | Health status |
| `/api/extract` | POST multipart `file` | PDF/TXT extraction |
| `/api/generate` | POST JSON + `X-Access-Code` | AI output |

Generation accepts `tool`, `source`, `kind`, `language`, `level`, `detail`, `mode`, `instructions`, and `count`. Responses contain `result` or `error`. Limits: 5 MB files, 40 PDF pages, 24,000 text characters; no OCR.

## AWS Level 3

The application was deployed to EC2 using Terraform and Bash user-data. Demo: https://16.171.54.19 (availability depends on the running instance and certificate). See the [deployment guide](docs/DEPLOYMENT.md), [project report](docs/PROJECT_REPORT.md), [QA report](docs/QA.md) and [development log](docs/DEVELOPMENT_LOG.md).
