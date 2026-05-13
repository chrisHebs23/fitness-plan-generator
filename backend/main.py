from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models import PlanRequest, GeneratedPlan, PlanResponse
from services import run_plan_graph, ingest_pdf, list_plans, get_plan_by_id


# FastAPI app instance
app = FastAPI(title="Fitness Plan Generator API")

# CORS middleware — allow frontend origin


@app.get("/")
async def health_check():
    # Health check endpoint — returns {"status": "ok"}
    pass


@app.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    # Accepts a PDF upload, chunks and embeds it into the pgvector `documents` table
    pass


@app.post("/plan", response_model=GeneratedPlan)
async def create_plan(request: PlanRequest):
    # Runs the LangGraph agent (retrieve → analyse → generate) and returns a GeneratedPlan
    pass


@app.get("/plans", response_model=list[PlanResponse])
async def get_plans():
    # Returns all stored plans from the Supabase `plans` table
    pass


@app.get("/plans/{plan_id}", response_model=PlanResponse)
async def get_plan(plan_id: int):
    # Returns a single plan by id
    pass
