# Agentic AI System Project Report: Research Paper Assistant

## 1. Introduction
This project implements an Agentic AI System designed as a **Research Paper Assistant**. The system is built using Python, Streamlit, and the Gemini Large Language Model (LLM). Its primary purpose is to autonomously search for, analyze, and structure academic research papers based on a user-provided goal.

## 2. Tools and Technologies Used
- **Programming Language:** Python 3
- **User Interface:** Streamlit (Provides a simple, interactive web UI)
- **Agent Intelligence:** Google Gemini API (`google-generativeai`)
- **Web Search Tool:** DuckDuckGo Search API (`duckduckgo-search`)
- **Data Storage (Memory):** Pandas (for structuring and saving to `.csv`)
- **JSON Processing:** Built-in Python `json` library for parsing LLM structured outputs.

## 3. System Architecture
*[PLACEHOLDER: Insert System Architecture Diagram Here]*

## 4. Fulfilling Core Requirements
1. **Goal Understanding:** The Streamlit app accepts an open-ended user goal.
2. **Planning:** The LLM generates a step-by-step numbered plan before executing tools.
3. **Tool Use:** We used two external tools: Web Search (DDGS) and Data Storage (CSV).
4. **Memory/Data Storage:** The agent actively persists the structured data into `research_memory.csv`.
5. **Final Output:** The agent synthesizes a structured Markdown response.

## 5. Sample Input and Output
**Sample User Input:**
> *"Find 5 recent research papers about Agentic AI in software engineering and summarize them."*

**System Execution Trace & Output:**
1. **Plan Generated**: The LLM outputs a 4-step plan (Search, Analyze, Save, Summarize).
2. **Tool Execution**: The system queries DuckDuckGo for *"Agentic AI software engineering research paper"*.
3. **Data Analysis**: The LLM parses the raw HTML snippets and formats them into a JSON array.
4. **Memory Storage**: The data is successfully saved to `research_memory.csv`.
5. **Final Answer**:
> ### Executive Summary
> Recent research in Agentic AI within software engineering focuses on autonomous coding, debugging, and multi-agent collaborative frameworks.
> 
> ### Research Papers
> | Title | Summary | Link |
> |---|---|---|
> | SWE-agent: Agent-Computer Interfaces... | Introduces an agent that interacts with a terminal to resolve GitHub issues. | https://arxiv.org/... |
> | AutoCoder: Enhancing Code LLMs... | Discusses multi-agent systems for code generation and testing. | https://arxiv.org/... |
> 
> ### Recommendation
> We highly recommend starting with **SWE-agent** as it provides a practical framework for evaluating agentic coding capabilities.

## 6. System Screenshots
*[PLACEHOLDER: Insert Screenshots of the Working System Here]*

## 7. Short Reflection: What Makes This System Agentic?
This system demonstrates "agentic" properties because it is not entirely reactive. A standard LLM simply predicts the next word based on a prompt. This system, however, exhibits **Autonomy** and **Orchestration**. 

When given a high-level goal, the system does not just guess the answer; it recognizes that it lacks the current information, plans out how to get it, actively reaches out to an external environment (the web via DuckDuckGo), structures that unstructured data, commits it to memory (CSV), and only then answers the user. This loop of *Plan -> Execute Tool -> Analyze -> Synthesize* is the foundational defining characteristic of Agentic AI.

## 8. Complete Source Code

### requirements.txt
```text
streamlit==1.32.0
google-generativeai>=0.8.0
duckduckgo-search>=6.0.0
pandas==2.2.1
```

### agent.py
```python
# [See agent.py file for complete code]
```

### app.py
```python
# [See app.py file for complete code]
```
