import warnings
warnings.filterwarnings("ignore")
import streamlit as st
import os
import pandas as pd
from dotenv import load_dotenv
from agent import ResearchAgent
import datetime

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Agentic AI Research Assistant", page_icon="🤖", layout="wide")

st.title("🤖 Agentic AI Research Paper Assistant")
st.markdown("An autonomous research agent powered by OpenRouter and GroqCloud open-source models.")

# Sidebar for Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Check environment variables
    env_openrouter = os.getenv("OPENROUTER_API_KEY", "")
    env_groq = os.getenv("GROQ_API_KEY", "")
    
    openrouter_key = env_openrouter
    groq_key = env_groq
    
    # Only show inputs if keys are completely missing from .env
    if not env_openrouter and not env_groq:
        st.warning("⚠️ No API keys found in .env file.")
        openrouter_key = st.text_input("OpenRouter API Key", type="password")
        groq_key = st.text_input("Groq API Key (Fallback)", type="password")
    
    st.markdown("---")
    st.markdown("**System Status:**")
    if openrouter_key:
        st.success("✅ OpenRouter Authenticated")
    else:
        st.error("❌ OpenRouter Key Missing")
        
    if groq_key:
        st.success("✅ Groq Authenticated")
    else:
        st.error("❌ Groq Key Missing")
        
    st.markdown("---")
    st.markdown("**Architecture:**")
    st.markdown("1. **User Goal** 🎯")
    st.markdown("2. **Dynamic LLM Planner** 🧠")
    st.markdown("3. **Intelligent Search Execution** 🛠️")
    st.markdown("4. **Multi-Stage Deep Analysis** 📊")
    st.markdown("5. **Extended Memory Storage** 💾")
    st.markdown("6. **Strict Synthesis Formatting** 📝")

# Container for live agent logs
log_container = st.empty()

def agent_ui_callback(message):
    """Callback function passed to the agent to render live logs in the UI."""
    with log_container:
        st.toast(message)

user_goal = st.text_area("Enter your research goal:", placeholder="e.g., Find 5 recent research papers about Agentic AI in software engineering and compare their methodologies.")

if st.button("Run Agentic Task"):
    if not user_goal:
        st.warning("Please enter a research goal.")
    elif not openrouter_key and not groq_key:
        st.error("Please provide at least one valid API Key (OpenRouter or Groq) in the sidebar.")
    else:
        try:
            # Initialize Agent with UI callback for live tracking
            agent = ResearchAgent(
                openrouter_key=openrouter_key,
                groq_key=groq_key,
                ui_callback=agent_ui_callback
            )
            
            with st.status("Agentic Process Executing...", expanded=True) as status:
                st.write("Initializing autonomous planner...")
                
                # Step 1: Planning
                st.subheader("1. Agentic Planning 🧠")
                plan = agent.plan_task(user_goal)
                st.markdown(plan)
                st.progress(20)
                
                # Step 2: Tool Use (Search)
                st.subheader("2. Search Strategy 🔍")
                search_query = agent.extract_search_query(user_goal)
                st.write(f"**Executing Search Tool for:** `{search_query}`")
                
                raw_results = agent.tool_search_papers(search_query)
                st.success(f"Retrieved {len(raw_results)} results from DuckDuckGo.")
                st.progress(40)
                
                # Step 3: Result Analysis
                st.subheader("3. Deep Result Analysis 📊")
                st.write("Agent is analyzing and structuring the raw data using LLM...")
                structured_data = agent.analyze_results(raw_results)
                st.dataframe(pd.DataFrame(structured_data))
                st.progress(60)
                
                # Step 4: Memory / Data Storage
                st.subheader("4. Memory Storage 💾")
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Append required metadata to each row for the extended memory
                memory_data = []
                for row in structured_data:
                    memory_row = {
                        "Timestamp": timestamp,
                        "User Query": user_goal,
                        "Generated Search Query": search_query,
                        "Title": row.get("Title", ""),
                        "Summary": row.get("Summary", ""),
                        "Link": row.get("Link", "")
                    }
                    memory_data.append(memory_row)
                    
                save_status = agent.tool_save_to_csv(memory_data, "research_memory.csv")
                st.success(save_status)
                st.progress(80)
                
                # Step 5: Final Output
                st.subheader("5. Final Synthesis 📝")
                st.write("Agent is compiling the final structured output...")
                final_answer = agent.generate_final_answer(user_goal, structured_data)
                
                status.update(label="Agentic Task Completed Successfully!", state="complete", expanded=False)
                st.progress(100)
                
            # Render Final Output outside the status block for better UX
            st.markdown(final_answer)
            
            # Offer download of the CSV
            if os.path.exists("research_memory.csv"):
                with open("research_memory.csv", "rb") as f:
                    st.download_button(
                        label="Download Extended Memory CSV",
                        data=f,
                        file_name="research_memory.csv",
                        mime="text/csv"
                    )
            
            st.balloons()
            
        except Exception as e:
            st.error(f"Agent Execution Failed: {str(e)}")
            st.warning("⚠️ All API models were exhausted. You may have hit a rate limit.")
            
            st.info("You can temporarily override your API keys below to continue your demonstration:")
            new_or = st.text_input("Override OpenRouter API Key", type="password", key="override_or")
            new_groq = st.text_input("Override Groq API Key", type="password", key="override_groq")
            
            if st.button("Update Keys and Retry"):
                if new_or: os.environ["OPENROUTER_API_KEY"] = new_or
                if new_groq: os.environ["GROQ_API_KEY"] = new_groq
                st.rerun()
