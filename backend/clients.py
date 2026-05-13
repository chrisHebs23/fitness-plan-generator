import os
from supabase import create_client, Client
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from models import GeneratedPlan
from dotenv import load_dotenv

load_dotenv()

# Gemini chat model client (used by LangGraph nodes)
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite", temperature=1.0
).with_structured_output(schema=GeneratedPlan.model_json_schema(), method="json_schema")

# Gemini embeddings client (used for ingest + retrieval queries)
embedding = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    output_dimensionality=768,
)

# Supabase client (used for storage + pgvector queries + plans table)
url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)
