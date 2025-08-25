import config
from utils.mcp_clients import create_mcp_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from .prompts import repo_analysis_prompt

class GitHubRepoAnalyzerWithComposio:
    def __init__(self, llm):
        if not llm:
            raise ValueError("LLM instance is required")
        self.llm = llm

    async def analyze_repository(self, github_url: str, status_placeholder):
        if not config.COMPOSIO_URL:
            raise ValueError("COMPOSIO_MCP_URL not set")

        status_placeholder.info("🔄 Connecting to MCP servers...")
        mcp_client = create_mcp_client(config.GITHUB_TOKEN, config.COMPOSIO_URL)

        async with mcp_client.session("github") as gh_session, \
                   mcp_client.session("composio") as co_session:
            
            status_placeholder.info("📦 Loading MCP tools...")
            tools = []
            tools += await load_mcp_tools(gh_session)
            tools += await load_mcp_tools(co_session)
            status_placeholder.success(f"✅ Loaded {len(tools)} MCP tools")

            status_placeholder.info("🤖 Creating LangGraph agent...")
            agent = create_react_agent(self.llm, tools)
            status_placeholder.success("✅ Agent created")

            prompt = repo_analysis_prompt(github_url)

            status_placeholder.info(f"🔍 Starting analysis of repository...")
            try:
                response = await agent.ainvoke({
                    "messages": [{"role": "user", "content": prompt}]
                })
                status_placeholder.success("✅ Analysis completed!")
                return response["messages"][-1].content
            except Exception as e:
                status_placeholder.error(f"❌ Error during analysis: {e}")
                return f"❌ Error during analysis: {str(e)}"
