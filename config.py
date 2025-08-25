import os
from dotenv import load_dotenv

load_dotenv()

API_KEY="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"
API_BASE = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
GITHUB_TOKEN = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN", "")
COMPOSIO_URL = os.getenv("COMPOSIO_MCP_URL", "")
