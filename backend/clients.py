import os

from supabase import create_client, Client
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings


# Gemini chat model client (used by LangGraph nodes)


# Gemini embeddings client (used for ingest + retrieval queries)


# Supabase client (used for storage + pgvector queries + plans table)
