from langchain_mcp_adapters.client import MultiServerMCPClient

def create_mcp_client(github_token: str, composio_url: str):
    return MultiServerMCPClient({
        "github": {
            "command": "npx",
            "args": ["-y", "@modelcontextprotocol/server-github"],
            "transport": "stdio",
            "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": github_token},
        },
        "composio": {
            "url": composio_url,
            "transport": "streamable_http",
        },
    })
