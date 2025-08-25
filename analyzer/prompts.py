def repo_analysis_prompt(github_url: str) -> str:
    return f"""
Please analyze the GitHub repository: {github_url}, and extract the owner and repository name from the URL.

1. It can be in one of two formats:
   • Repository root: https://github.com/<owner>/<repo>
   • Specific folder: https://github.com/<owner>/<repo>/tree/<branch>/<folder>

   ✅ Example A (repo root):  
   Input: "https://github.com/owner123/my-repo"  
   → Owner = "owner123", Repo = "my-repo", analyze full repo.

   ✅ Example B (specific folder):  
   Input: "https://github.com/patchy631/ai-engineering-hub/tree/main/Youtube-trend-analysis"  
   → Owner = "patchy631", Repo = "ai-engineering-hub", analyze only "Youtube-trend-analysis" folder.

2.from the extracted owner and repository name from  URL,  use the GitHub tools to:
    1. Get the repository contents (root directory)
    2. Read the README file
    3. Identify the tech stack by examining configuration files
    4. Get recent commit history
    5. Use Firecrawl to find learning resources for the identified technologies
    6. finally create comphrensive summary about the repository and, scope of improvements aswell
    6.remember to use only english, and use clear formatting
"""

