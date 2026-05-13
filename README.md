# fitness-plan-generator

Evidence-based fitness plan generator powered by Retrieval-Augmented Generation.
A user submits their goals, equipment, and constraints; the backend retrieves
relevant chunks from a corpus of ingested research papers, has Gemini analyse
them, and produces a weekly training plan plus nutrition guidelines — every
recommendation grounded in citations that link back to the source research.

## Stack

- **Frontend:** Next.js 14 (app router) + Tailwind CSS — hosted on Vercel
- **Backend:** Python + FastAPI — hosted on Render
- **Database:** Supabase (Postgres + pgvector + Storage)
- **AI:** Gemini API via LangChain + LangGraph

## Project structure

```
fitness-plan-generator/
  frontend/    ← Next.js app
  backend/     ← FastAPI app
  README.md
  .gitignore
```

## Architecture

The `/plan` endpoint runs a three-node LangGraph:

```
retrieve_research → analyse_research → generate_plan
```

1. **retrieve_research** — embeds the user's goals, queries the pgvector
   `match_documents` RPC, returns the top 5 most relevant chunks.
2. **analyse_research** — Gemini reads the chunks and extracts principles
   relevant to the user's goals.
3. **generate_plan** — produces a `GeneratedPlan` with citations linking
   claims back to the retrieved research.

## Supabase setup

Run the following two SQL commands against your Supabase project (after
enabling the `vector` extension under Database → Extensions):

```sql
-- Research paper chunks with embeddings
create table documents (
  id bigserial primary key,
  content text not null,
  metadata jsonb,
  embedding extensions.vector(768)
);

-- Generated plans per user
create table plans (
  id serial primary key,
  user_name text not null,
  goals text not null,
  fitness_level text not null,
  plan jsonb not null,
  created_at timestamptz default now()
);
```

You will also need a `match_documents` RPC for similarity search over the
`documents` table — used by the `retrieve_research` LangGraph node.

## Local development

### Backend (FastAPI)

```bash
cd backend
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then fill in values
uvicorn main:app --reload --port 8000
```

To ingest a research PDF into pgvector:

```bash
python seed.py path/to/paper.pdf
```

### Frontend (Next.js)

```bash
cd frontend
npm install
cp .env.local.example .env.local  # then fill in values
npm run dev
```

The Next.js app runs on `http://localhost:3000` and proxies requests
through its `/api/*` routes to the FastAPI backend on `http://localhost:8000`.

## Environment variables

### `backend/.env`

| Name             | Description                              |
| ---------------- | ---------------------------------------- |
| `GOOGLE_API_KEY` | Google AI Studio key for Gemini          |
| `SUPABASE_URL`   | Supabase project URL                     |
| `SUPABASE_KEY`   | Supabase service-role key                |

### `frontend/.env.local`

| Name                  | Description                                       |
| --------------------- | ------------------------------------------------- |
| `NEXT_PUBLIC_API_URL` | Public-facing app URL (used by client code)      |
| `API_URL`             | FastAPI backend URL (used by Next.js API routes) |

## API endpoints (FastAPI)

| Method | Path           | Description                                     |
| ------ | -------------- | ----------------------------------------------- |
| GET    | `/`            | Health check                                    |
| POST   | `/ingest`      | Upload a PDF — chunks and embeds into pgvector  |
| POST   | `/plan`        | Run the LangGraph agent, return `GeneratedPlan` |
| GET    | `/plans`       | List all stored plans                           |
| GET    | `/plans/{id}`  | Get a single plan by id                         |

## Deployment

### Backend → Render

1. Create a new **Web Service** in Render pointing at this repo.
2. Set the root directory to `backend`.
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables (`GOOGLE_API_KEY`, `SUPABASE_URL`, `SUPABASE_KEY`).

### Frontend → Vercel

1. Import this repo in Vercel.
2. Set the root directory to `frontend`.
3. Add environment variables:
   - `NEXT_PUBLIC_API_URL` — your Vercel deployment URL
   - `API_URL` — your Render backend URL (e.g. `https://<service>.onrender.com`)
4. Deploy.
# fitness-plan-generator
