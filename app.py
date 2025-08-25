import asyncio
import streamlit as st
import config
from llm import create_openrouter_llm
from analyzer.github_composio import GitHubRepoAnalyzerWithComposio


async def run_analysis(github_url, status_placeholder):
    llm = create_openrouter_llm()
    analyzer = GitHubRepoAnalyzerWithComposio(llm)
    result = await analyzer.analyze_repository(github_url, status_placeholder)
    
    # Debug: Print what we got
    print(f"Analysis result type: {type(result)}")
    print(f"Analysis result length: {len(str(result)) if result else 0}")
    
    return result


def main():
    st.set_page_config(page_title="GitHub Repository Analyzer", page_icon="🔍",layout="wide")
    st.title("🔍 GitHub Repository Analyzer")
    
    # Simple sidebar
    with st.sidebar:
        st.markdown("**Configuration Status**")
        st.write(f"🔑 OpenRouter: {'✅' if config.API_KEY else '❌'}")
        st.write(f"🐙 GitHub: {'✅' if config.GITHUB_TOKEN else '❌'}")
        st.write(f"🌐 Composio: {'✅' if config.COMPOSIO_URL else '❌'}")
    
    # Input
    github_url = st.text_input(
        "GitHub Repository URL",
        placeholder="https://github.com/owner/repository",
        value="https://github.com/OmkarGurav12/Stock__Analysis_Crewai"
    )
    
    # Analyze button
    if st.button("🚀 Analyze Repository", type="primary"):
        if not github_url:
            st.warning("Please enter a GitHub repository URL")
            return
            
        status_placeholder = st.empty()
        
        try:
            with st.spinner("Analyzing repository..."):
                result = asyncio.run(run_analysis(github_url, status_placeholder))
                
            status_placeholder.empty()
            
            # Display results
            if result and str(result).strip():
                st.success("✅ Analysis Complete")
                
                # Put analysis in a nice container
                with st.container():
                    st.markdown("### 📊 Repository Analysis")
                    
                    # Display in a black box with white text
                    with st.container():
                        st.markdown(
                            f"""
                            <div style="
        border: 1px solid #333333;
            border-radius: 8px;
            padding: 20px;
            margin: 10px 0;
            color: #ffffff;
            font-family: 'Courier New', monospace;
            line-height: 1.6;
            width: 100%;              /* take full horizontal space */
            max-height: 600px;        /* limit vertical size */
            overflow-y: auto;         /* vertical scroll */
            overflow-x: auto;         /* horizontal scroll */
            background-color: #0e1117;
        ">
            <pre style="
                margin: 0;
                padding: 0;
                white-space: pre;     /* preserve spacing, no wrapping */
                word-wrap: normal;    /* disable forced wrapping */
                color: #ffffff;
                background: transparent;
        ">{str(result)}</pre>
    </div>
                            """, 
                            unsafe_allow_html=True
                        )
                        
            else:
                st.error("❌ No analysis results returned - check console for details")
                
        except Exception as e:
            status_placeholder.empty()
            st.error(f"❌ Analysis failed: {str(e)}")
            # Show traceback only in debug
            if st.checkbox("Show debug details"):
                st.exception(e)


if __name__ == "__main__":
    main()
