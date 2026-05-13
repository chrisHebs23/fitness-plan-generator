import os
import sys
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from clients import (
    # gemini embeddings client
    # supabase client
)
from constants import CHUNK_SIZE, CHUNK_OVERLAP, DOCUMENTS_TABLE


# CLI script: ingest PDFs from a local directory into the Supabase `documents` table.
# Usage: python seed.py <path-to-pdf-or-directory>


def load_pdf(path: str):
    # Load a single PDF and return its pages
    pass


def chunk_documents(docs):
    # Split documents into RecursiveCharacterTextSplitter chunks
    pass


def embed_and_insert(chunks):
    # Embed each chunk via Gemini and insert into Supabase `documents`
    pass


def main():
    # Entry point — iterate over the input path and run the pipeline
    pass


if __name__ == "__main__":
    main()
