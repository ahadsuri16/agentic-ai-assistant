from docx import Document
from docx.shared import Pt, Inches
import os

def add_code_file(doc, title, filepath):
    doc.add_heading(title, level=3)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
            p = doc.add_paragraph(code)
            p.style.font.name = 'Courier New'
            p.style.font.size = Pt(9)
    except Exception as e:
        doc.add_paragraph(f"Error reading file: {str(e)}")

def create_report():
    doc = Document()
    
    # Title
    doc.add_heading('Agentic AI System Project Report: Research Paper Assistant', 0)
    
    # 1. Introduction
    doc.add_heading('1. Introduction', level=2)
    doc.add_paragraph(
        "This project implements an Agentic AI System designed as a Research Paper Assistant. "
        "The system is built using Python, Streamlit, and the Gemini Large Language Model (LLM). "
        "Its primary purpose is to autonomously search for, analyze, and structure academic research "
        "papers based on a user-provided goal."
    )
    doc.add_paragraph(
        "Unlike a standard conversational chatbot, this system demonstrates agentic behaviors by "
        "breaking down complex instructions into a clear plan, actively using external tools to gather "
        "data and persist memory, and finally synthesizing a structured answer."
    )
    
    # 2. Tools and Technologies Used
    doc.add_heading('2. Tools and Technologies Used', level=2)
    tools = [
        "Programming Language: Python 3",
        "User Interface: Streamlit (Provides a simple, interactive web UI)",
        "Agent Intelligence: Google Gemini API (google-generativeai)",
        "Web Search Tool: DuckDuckGo Search API (duckduckgo-search)",
        "Data Storage (Memory): Pandas (for structuring and saving to .csv)",
        "JSON Processing: Built-in Python json library for parsing LLM structured outputs."
    ]
    for tool in tools:
        doc.add_paragraph(tool, style='List Bullet')
        
    # 3. System Architecture
    doc.add_heading('3. System Architecture', level=2)
    p = doc.add_paragraph()
    r = p.add_run("[PLACEHOLDER: Insert System Architecture Diagram Here]")
    r.bold = True
    r.italic = True
    
    # 4. Fulfilling Core Requirements
    doc.add_heading('4. Fulfilling Core Requirements', level=2)
    reqs = [
        "Goal Understanding: The Streamlit app accepts an open-ended user goal.",
        "Planning: The LLM generates a step-by-step numbered plan before executing tools.",
        "Tool Use: We used two external tools: Web Search (DDGS) and Data Storage (CSV).",
        "Memory/Data Storage: The agent actively persists the structured data into research_memory.csv.",
        "Final Output: The agent synthesizes a structured Markdown response."
    ]
    for req in reqs:
        doc.add_paragraph(req, style='List Number')

    # 5. Sample Input and Output
    doc.add_heading('5. Sample Input and Output', level=2)
    p3 = doc.add_paragraph()
    p3.add_run("Sample User Input:").bold = True
    doc.add_paragraph('"Find 5 recent research papers about Agentic AI in software engineering and summarize them."', style='Quote')
    
    p4 = doc.add_paragraph()
    p4.add_run("System Execution Trace & Output:").bold = True
    trace = [
        "Plan Generated: The LLM outputs a 4-step plan.",
        "Tool Execution: The system queries DuckDuckGo.",
        "Data Analysis: The LLM parses the raw HTML snippets.",
        "Memory Storage: The data is successfully saved to research_memory.csv.",
        "Final Answer: The system generates an Executive Summary, a Comparison Table, and a Recommendation."
    ]
    for t in trace:
        doc.add_paragraph(t, style='List Number')
        
    # 6. System Screenshots
    doc.add_heading('6. System Screenshots', level=2)
    p2 = doc.add_paragraph()
    r2 = p2.add_run("[PLACEHOLDER: Insert Screenshots of the Working System Here]")
    r2.bold = True
    r2.italic = True
    
    # 7. Short Reflection
    doc.add_heading('7. Short Reflection: What Makes This System Agentic?', level=2)
    doc.add_paragraph(
        "This system demonstrates \"agentic\" properties because it is not entirely reactive. "
        "A standard LLM simply predicts the next word based on a prompt. This system, however, "
        "exhibits Autonomy and Orchestration. "
    )
    doc.add_paragraph(
        "When given a high-level goal, the system does not just guess the answer; it recognizes "
        "that it lacks the current information, plans out how to get it, actively reaches out to "
        "an external environment (the web via DuckDuckGo), structures that unstructured data, "
        "commits it to memory (CSV), and only then answers the user. This loop of "
        "Plan -> Execute Tool -> Analyze -> Synthesize is the foundational defining characteristic "
        "of Agentic AI."
    )
    
    # 8. Complete Source Code
    doc.add_heading('8. Complete Source Code', level=2)
    
    add_code_file(doc, "requirements.txt", "requirements.txt")
    add_code_file(doc, "agent.py", "agent.py")
    add_code_file(doc, "app.py", "app.py")
    
    doc.save('project_report.docx')
    print("Docx created successfully.")

if __name__ == "__main__":
    create_report()
