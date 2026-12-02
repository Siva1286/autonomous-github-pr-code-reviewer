import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

class Settings:
    APP_NAME = "Autonomous GitHub PR Code Reviewer"

    APP_ENV = os.getenv("APP_ENV", "development")
<<<<<<< HEAD

    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")

    GITHUB_WEBHOOK_SECRET = os.getenv(
        "GITHUB_WEBHOOK_SECRET", ""
    )

    LITELLM_MODEL = os.getenv(
        "LITELLM_MODEL", "ollama/llama3.2"
    )

    LITELLM_API_BASE = os.getenv(
        "LITELLM_API_BASE", "http://localhost:11434"
    )

    MAX_DIFF_CHARS = int(
        os.getenv("MAX_DIFF_CHARS", 12000)
    )

    GITHUB_API_URL = "https://api.github.com"

=======
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN","")
    GITHUB_WEBHOOK_SECRET : str = os.getenv("GITHUB_WEBHOOK_SECRET", "")
    LITELLM_MODEL : str = os.getenv("LITELLM_MODEL", "ollama/llama3.2")
    LITELLM_API_BASE :str = os.getenv("LITELLM_API_BASE", "http://localhost:11434")
    MAX_DIFF_CHARS : int  = int(os.getenv("MAX_DIFF_CHARS", 12000))
    GITHUB_API_URL : str = "https://api.github.com"
>>>>>>> origin/main
settings = Settings()
