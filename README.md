

# llmtxt

A web tool that generates structured `llm.txt` files for any website. Paste a URL, and the app crawls the site, extracts page titles, descriptions, and links, then outputs a clean markdown document formatted for LLM consumption — streamed to your browser in real time.

## Deliverables
[demo video](https://drive.google.com/file/d/1lYnt24hLE_IwefYfQDykdhQ0M48JCOkZ/view?usp=sharing)
[deployed site](https://llmtxt-iota.vercel.app/)

## Architecture

```
frontend/ — Next.js (App Router), TypeScript, Tailwind CSS
backend/  — FastAPI, SeleniumBase, Scrapy, Google Gemini
```

The frontend sends a URL to the backend via POST. The backend scrapes the site using a headless Chrome browser (SeleniumBase), extracts links with Scrapy's `LinkExtractor`, and streams markdown chunks back as a `StreamingResponse`. The frontend reads the stream and renders content progressively.

## Prerequisites

- [Node.js](https://nodejs.org/) v18+
- [Docker](https://www.docker.com/) (recommended for backend)
- Python 3.12+ (only if running backend without Docker)

## Backend Setup

The backend uses SeleniumBase which requires a Chromium binary. **Docker is the recommended approach** since the Dockerfile handles all system dependencies automatically.

### Environment Variables

Create a `backend/.env` file:

```
GEMINI_API_KEY=your_gemini_api_key_here
```

The `GEMINI_API_KEY` is only required if you want to use the AI-assisted description feature. The app works without it.

### Option A: Docker (Recommended)

```bash
cd backend
docker build -t llmtxt-backend .
docker run -p 8000:8000 --env-file .env -e PORT=8000 llmtxt-backend
```

The backend will be available at `http://localhost:8000`.

### Option B: Virtual Environment

If you prefer running without Docker, you'll need Chromium and ChromeDriver installed on your system.

```bash
cd backend
python -m venv venv

# Activate the virtual environment
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
uvicorn server:app --host 127.0.0.1 --port 8000
```

> **Note:** SeleniumBase will attempt to auto-download a compatible ChromeDriver, but system-level Chromium must be installed separately. On Debian/Ubuntu: `apt install chromium chromium-driver`. On macOS: `brew install --cask chromium`.

## Frontend Setup

```bash
cd frontend
npm install
```

Create a `frontend/.env.local` file pointing to your backend:

```
NEXT_PUBLIC_BACKEND_ENDPOINT=http://localhost:8000
```

Then start the dev server:

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`.


## Deployment

### Backend — Railway

The backend is designed for [Railway](https://railway.app/), which auto-detects the Dockerfile.

1. Create a new project on Railway and connect your GitHub repo.
2. Set the **root directory** to `backend`.
3. Railway will detect the `Dockerfile` and build automatically.
4. Add the following **environment variables** in the Railway dashboard under your service's **Variables** tab:

   | Variable | Value |
   |---|---|
   | `PORT` | Set automatically by Railway — do not override |
   | `GEMINI_API_KEY` | Your Gemini API key (optional, only for AI-assisted mode) |

5. Deploy. Railway assigns a public URL (e.g. `https://your-backend.up.railway.app`). Copy this URL — you'll need it for the frontend.

> **Note on resources:** The backend runs headless Chrome inside Docker, which is memory-intensive. Railway's free tier (512MB) may be tight — if you see scrapes hanging or failing silently, upgrade to a plan with at least 1GB RAM.

### Frontend — Vercel

The frontend is a standard Next.js app that deploys to [Vercel](https://vercel.com/) with zero config.

1. Create a new project on Vercel and import your GitHub repo.
2. Set the **root directory** to `frontend`.
3. Set the **framework preset** to Next.js (Vercel usually auto-detects this).
4. Add the following **environment variable** in the Vercel dashboard under **Settings → Environment Variables**:

   | Variable | Value |
   |---|---|
   | `NEXT_PUBLIC_BACKEND_ENDPOINT` | Your Railway backend URL (e.g. `https://your-backend.up.railway.app`) |

5. Deploy. Vercel will run `npm install` and `npm run build` automatically.

> **CORS:** If your Vercel deployment URL differs from what's listed in `server.py`'s `origins` list, add it there. Otherwise the browser will block requests to the backend.

### Verifying the Deployment

1. Open your Vercel frontend URL.
2. Paste any website URL and click submit.
3. You should see markdown content streaming in within a few seconds.
4. If nothing appears, check Railway logs for errors (Dashboard → your service → **Logs**).

## API Reference

### `POST /urls`

Generates an `llm.txt` file for the given URL. Returns a streamed plain-text response.

**Request body:**

```json
{
  "url": "https://example.com",
  "ai_assisted": false
}
```

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string | yes | The target website URL |
| `ai_assisted` | boolean | no | Enable Gemini-powered summaries (default: `false`) |

**Response:** Streamed `text/plain` markdown content.

**Rate limit:** 3 requests per minute per IP.

## Project Structure

```
frontend/
├── app/
│   ├── page.tsx              # Home page
│   └── globals.css           # Global styles
├── components/
│   ├── atoms/                # Basic UI elements (Heading, Description, ToastAlert, SubmitButton)
│   ├── molecules/            # Composed components (UrlInput, MarkdownViewer, MarkdownToolbar, Toggle)
│   └── organisms/            # Stateful page sections (LlmMainBody)
└── utils/
    └── fetcher.tsx           # Streaming fetch client

backend/
├── server.py                 # FastAPI app, routes, rate limiting
├── services/
│   └── ScrapeService.py      # Scraping logic, Gemini integration
├── Dockerfile
├── requirements.txt
└── .env                      # Environment variables (not committed)
```
