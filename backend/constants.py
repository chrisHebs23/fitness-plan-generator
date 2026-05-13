# Shared constants used across the backend


# Embedding model + dimensionality (matches pgvector column size)
EMBEDDING_MODEL = "models/embedding-001"
EMBEDDING_DIM = 768


# Retrieval settings
TOP_K_CHUNKS = 5
MATCH_FUNCTION_NAME = "match_documents"

# PDF chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

# Supabase table names
DOCUMENTS_TABLE = "documents"
PLANS_TABLE = "plans"
