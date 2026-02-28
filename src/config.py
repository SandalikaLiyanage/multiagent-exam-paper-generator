"""Centralized configuration for the exam question generator system."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ── Project paths ──────────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).parent.parent.resolve()
DATA_DIR = PROJECT_ROOT / "data"

# Software Reliability module paths
SWR_DIR = DATA_DIR / "sw_relaiability"
SWR_SLIDES_MD = SWR_DIR / "lecture_slides-md"
SWR_TRANSCRIPTIONS = SWR_DIR / "lecture_transcriptions"
SWR_SLIDES_RAW = SWR_DIR / "lecture_slides-raw"
SWR_PAST_PAPERS = SWR_DIR / "past_papers"
SWR_PAST_PAPERS_PARSED = SWR_DIR / "past_papers_parsed"

# Output paths
VECTORSTORE_DIR = DATA_DIR / "vectorstore"
OUTPUTS_DIR = DATA_DIR / "outputs"

# Ensure output directories exist
VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
SWR_PAST_PAPERS_PARSED.mkdir(parents=True, exist_ok=True)

# ── API keys & LLM settings ───────────────────────────────────────────────────
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3:70b")

# ── Embedding settings ────────────────────────────────────────────────────────
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

# ── ChromaDB settings ─────────────────────────────────────────────────────────
CHROMA_COLLECTION_LECTURES = "swr_lectures"
CHROMA_COLLECTION_PAST_PAPERS = "swr_past_papers"

# ── RAG settings ──────────────────────────────────────────────────────────────
CHUNK_SIZE = 1000          # fallback chunk size for recursive splitter
CHUNK_OVERLAP = 200        # overlap between chunks
TOP_K_RETRIEVAL = 5        # number of chunks to retrieve per query

# ── Module metadata ───────────────────────────────────────────────────────────
MODULE_CODE = "SENG 44212"
MODULE_NAME = "Software Safety and Reliability"
UNIVERSITY = "University of Kelaniya"
FACULTY = "Faculty of Science"
DEGREE = "BSc (Honours) in Software Engineering"
EXAM_DURATION = "2 hours"
TOTAL_MARKS = 100
NUM_QUESTIONS = 5
MARKS_PER_QUESTION = 20
MIN_PARTS_PER_QUESTION = 4
MAX_PARTS_PER_QUESTION = 5

# ── Bloom's taxonomy levels ───────────────────────────────────────────────────
BLOOMS_LEVELS = [
    "Remember",
    "Understand",
    "Apply",
    "Analyze",
    "Evaluate",
    "Create",
]
