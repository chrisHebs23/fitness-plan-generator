from typing import Annotated, Optional, TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from models import PlanRequest, GeneratedPlan, PlanResponse
from clients import (
    # gemini chat client
    # gemini embeddings client
    # supabase client
)
from instructions import SYSTEM_PROMPT
from constants import TOP_K_CHUNKS, MATCH_FUNCTION_NAME


# Shared state passed between LangGraph nodes
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    user_input: PlanRequest
    retrieved_chunks: list[str]
    analysis: str
    plan: Optional[GeneratedPlan]


def retrieve_research(state: AgentState) -> AgentState:
    # Embed the user's goals and query the pgvector `match_documents` RPC
    # Returns top-K relevant research chunks for the user's goals
    pass


def analyse_research(state: AgentState) -> AgentState:
    # Gemini reads retrieved chunks and extracts key principles for the user's goals
    pass


def generate_plan(state: AgentState) -> AgentState:
    # Produces a GeneratedPlan with citations linking back to retrieved research
    pass


def build_graph():
    # Wire retrieve_research → analyse_research → generate_plan
    pass


# Compiled graph instance


async def run_plan_graph(request: PlanRequest) -> GeneratedPlan:
    # Entry point called by POST /plan — invokes the compiled graph and returns the plan
    pass


async def ingest_pdf(file_bytes: bytes, filename: str) -> dict:
    # Load PDF, split into chunks, embed via Gemini, insert into Supabase `documents`
    pass


async def list_plans() -> list[PlanResponse]:
    # Select all rows from the Supabase `plans` table
    pass


async def get_plan_by_id(plan_id: int) -> PlanResponse:
    # Select a single row from the Supabase `plans` table
    pass
