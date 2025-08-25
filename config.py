import os
from dotenv import load_dotenv

load_dotenv()

API_KEY= os.getenv("OPENROUTER_API_KEY")
API_BASE = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
GITHUB_TOKEN = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN", "")
COMPOSIO_URL = os.getenv("COMPOSIO_MCP_URL", "")
