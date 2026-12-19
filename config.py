import os
from dotenv import load_dotenv

load_dotenv()

# Google API Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Gemini Model
GEMINI_MODEL = "gemini-2.0-flash"

# Document Processing
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# ChromaDB Configuration
# ChromaDB Configuration
CHROMA_DIR = os.path.join(os.getcwd(), "chroma_db")
COLLECTION_NAME = "campus_documents"
# Retrieval Configuration
TOP_K = 5


# Validate Configuration
def validate_config():
    if not GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Please add it to your .env file."
        )
    return True