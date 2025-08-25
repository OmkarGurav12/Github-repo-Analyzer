# 🔎 GitHub Repository Analyzer

An **AI-powered repository analyzer** built with **LangGraph**, **GitHub MCP tools**, **Firecrawl MCP server**, and **OpenRouter LLMs**.

This project analyzes GitHub repositories and provides comprehensive insights including structure analysis, tech stack detection, and learning resources.

## ✨ Features

- **📂 Repository Analysis** - Extract files, directories, commits, and metadata via GitHub MCP
- **📝 Smart Summarization** - AI-powered analysis of README, code structure, and project purpose  
- **🧑‍💻 Tech Stack Detection** - Automatically identify frameworks, libraries, and technologies
- **🌐 Learning Resources** - Find tutorials and documentation via Firecrawl MCP integration
- **🎨 Clean UI** - Beautiful Streamlit interface with organized results
- **🔄 Extensible** - Easy to add new MCP servers and analysis features

## 📂 Project Structure

```
Github-repo-Analyzer/
├── analyzer/
│   ├── github_composio.py    # Main analysis logic
│   └── prompts.py            # LLM prompt templates
├── utils/
│   └── mcp_clients.py        # MCP client managers
├── app.py                    # Streamlit UI application  
├── llm.py                    # OpenRouter LLM configuration
├── config.py                 # Environment configuration
├── .env                      # API keys (create this file)
├── pyproject.toml            # Dependencies
└── README.md                 # This file
```

## ⚡ Quick Setup

### 1. Clone & Install

```bash
git clone https://github.com/OmkarGurav12/Github-repo-Analyzer.git
cd github-repo-analyzer

# Setup environment
uv venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# Install dependencies
uv pip install -e .
```

### 2. Configure API Keys

Create a `.env` file:

```env
OPENROUTER_API_KEY=sk-or-v1-your-openrouter-key
GITHUB_TOKEN=ghp_your-github-token  
FIRECRAWL_API_KEY=your-firecrawl-key
COMPOSIO_MCP_URL=http://localhost:8000/mcp
```


### 3. Setting Up Firecrawl MCP via Composio (Remote HTTP Endpoint)

This section walks you through deploying a **persistent, remote Firecrawl MCP server** using Composio, and extracting its HTTP-stream URL for configuring your MCP client.

#### Step 1: Create the Firecrawl MCP Server

1. Go to the **Composio MCP Dashboard** (e.g., `mcp.composio.dev/firecrawl`).
2. Click **“Add new MCP server”** or “Create Server”.
3. Choose **Firecrawl** as the application.
4. Enter your **Firecrawl API key** when prompted.
5. Select the **available features** you'd like to enable.
6. Complete the server creation process.
7. Once created, **copy the generated server URL** (usually an HTTP-stream/SSE endpoint).

#### Step 2: Configure Your `.env` or MCP Client

Insert the obtained URL into your environment configuration:

```env
COMPOSIO_MCP_URL=https://mcp.composio.dev/composio/server/your-secret/mcp?include_composio_helper_actions=true

```



### 4. Run the Application

**Streamlit UI:**
```bash
streamlit run app.py
```
Open http://localhost:8501



## 🔧 Configuration

### Required API Keys

| Service | Purpose | Get Key From |
|---------|---------|--------------|
| OpenRouter | LLM access | https://openrouter.ai/keys |
| GitHub | Repository access | https://github.com/settings/tokens |
| Firecrawl | Web scraping | https://firecrawl.dev |

## 🚀 Usage Examples

### Basic Repository Analysis
```python
from analyzer.github_composio import GitHubRepoAnalyzerWithComposio
from llm import create_openrouter_llm

llm = create_openrouter_llm()
analyzer = GitHubRepoAnalyzerWithComposio(llm)
result = await analyzer.analyze_repository("https://github.com/microsoft/vscode")
print(result)
```

### Using Different Models
```python
# In llm.py, change the model:
llm = ChatOpenAI(model="anthropic/claude-3.5-sonnet")  # Claude
llm = ChatOpenAI(model="openai/gpt-4o")                # GPT-4
llm = ChatOpenAI(model="google/gemini-pro-1.5")        # Gemini
```

## 📊 Output Example

The analyzer provides structured insights including:

- **Repository Overview** - Stars, forks, description, license
- **Technical Analysis** - Languages, frameworks, dependencies  
- **Development Activity** - Recent commits, contributors, issues
- **Project Health** - Maintenance status, documentation quality
- **Learning Resources** - Relevant tutorials and documentation links
- **Recommendations** - Suggestions for contributors and users



## 📋 Troubleshooting

### Common Issues

**"No analysis results returned"**
- Check your API keys are correctly set
- Verify MCP servers are running
- Check repository URL is accessible

**"Authentication Error (401)"**
- Verify OpenRouter API key format: `sk-or-v1-...`
- Check if you have credits in your OpenRouter account
- Ensure GitHub token has proper permissions

**"Module not found"**
- Run `uv pip install -e .` to install dependencies
- Activate your virtual environment


This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LangGraph** for agent orchestration
- **Model Context Protocol (MCP)** for tool integration  
- **OpenRouter** for LLM access
- **Composio** for MCP server management
- **Streamlit** for the web interface

---

<div align="center">

**Star ⭐ this repository if you find it helpful!**


</div>