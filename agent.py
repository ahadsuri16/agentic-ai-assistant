import warnings
warnings.filterwarnings("ignore")
import json
import os
import pandas as pd
from ddgs import DDGS
from openai import OpenAI

class ResearchAgent:
    """
    An Agentic AI Assistant that breaks down a goal, executes tools,
    stores memory, and provides a final answer using OpenRouter and Groq fallbacks.
    """
    def __init__(self, openrouter_key=None, groq_key=None, ui_callback=None):
        self.ui_callback = ui_callback
        
        # We will initialize available clients
        self.clients = []
        
        # 1. OpenRouter (Primary)
        if openrouter_key:
            self.clients.append({
                "provider": "OpenRouter",
                "client": OpenAI(
                    base_url="https://openrouter.ai/api/v1",
                    api_key=openrouter_key
                ),
                "models": [
                    "deepseek/deepseek-chat",
                    "meta-llama/llama-3.3-70b-instruct",
                    "qwen/qwen-32b-instruct"
                ]
            })
            
        # 2. Groq (Fallback)
        if groq_key:
            self.clients.append({
                "provider": "Groq",
                "client": OpenAI(
                    base_url="https://api.groq.com/openai/v1",
                    api_key=groq_key
                ),
                "models": [
                    "llama3-70b-8192",
                    "mixtral-8x7b-32768"
                ]
            })
            
        if not self.clients:
            raise ValueError("No valid API keys provided for OpenRouter or Groq.")

    def log(self, message):
        """Helper to send logs to the UI."""
        if self.ui_callback:
            self.ui_callback(message)

    def _generate_with_retry(self, prompt, is_json=False):
        """Tries to generate content across multiple models and providers."""
        last_exception = None
        
        messages = [
            {"role": "system", "content": "You are a highly capable agentic AI system."},
            {"role": "user", "content": prompt}
        ]
        
        for provider_config in self.clients:
            provider_name = provider_config["provider"]
            client = provider_config["client"]
            
            for model_name in provider_config["models"]:
                try:
                    self.log(f"Attempting generation with **{provider_name}** (`{model_name}`)...")
                    
                    response = client.chat.completions.create(
                        model=model_name,
                        messages=messages,
                        temperature=0.3,
                        max_tokens=2000
                    )
                    
                    content = response.choices[0].message.content
                    self.log(f"✅ Success using **{provider_name}** (`{model_name}`).")
                    return content
                    
                except Exception as e:
                    last_exception = e
                    self.log(f"⚠️ **{provider_name}** (`{model_name}`) failed: `{str(e)}`")
                    continue # Try next model
                    
        # If all models across all providers fail
        raise RuntimeError(f"All providers and models exhausted. Last error: {str(last_exception)}")

    def tool_search_papers(self, query, max_results=10):
        """Tool 1: Web Search for retrieving research papers."""
        results = []
        ddgs = DDGS()
        
        # Primary Search
        for r in ddgs.text(query, max_results=max_results):
            results.append({
                "title": r.get("title", "No Title"),
                "link": r.get("href", ""),
                "snippet": r.get("body", "")
            })
            
        # Fallback Search if primary fails (e.g. query too complex)
        if len(results) == 0:
            self.log(f"⚠️ Search for '{query}' returned 0 results. Retrying with simplified query...")
            simplified_query = " ".join(query.split()[:3])
            for r in ddgs.text(simplified_query, max_results=max_results):
                results.append({
                    "title": r.get("title", "No Title"),
                    "link": r.get("href", ""),
                    "snippet": r.get("body", "")
                })
                
        if len(results) == 0:
            raise ValueError(f"DuckDuckGo search returned 0 results even after fallback for query: '{query}'.")
            
        return results

    def tool_save_to_csv(self, data, filename="research_memory.csv"):
        """Tool 2: Data Storage for saving extended results (Memory)."""
        if not isinstance(data, list) or len(data) == 0:
            raise ValueError("Invalid data format for CSV storage.")
            
        df = pd.DataFrame(data)
        # Ensure new data is appended to memory if file exists, or create new
        if os.path.exists(filename):
            df.to_csv(filename, mode='a', header=False, index=False)
        else:
            df.to_csv(filename, index=False)
            
        return f"Successfully saved {len(data)} records to {filename}."

    def plan_task(self, goal):
        """Step 1: LLM Planner understands the goal and dynamically plans steps."""
        prompt = f"""
        You are an intelligent Agentic AI planner for an advanced Academic Research System.
        Analyze the user's objective and dynamically design a specific execution plan tailored to their needs.
        Do not output a generic plan. If they want trends, plan for trend analysis. If they want comparisons, plan for methodology comparisons.
        
        User Goal: "{goal}"
        
        Output a detailed markdown numbered list of the reasoning and planning steps you will take to autonomously execute this objective.
        """
        return self._generate_with_retry(prompt)

    def extract_search_query(self, goal):
        """Helper to let the LLM decide the best academic search query."""
        prompt = f"""
        Based on the user goal: "{goal}"
        Generate a simple, broad search query for DuckDuckGo.
        CRITICAL: Keep it to 3-5 keywords maximum. Do NOT use advanced search operators (e.g. site:, filetype:, quotes).
        Only return the raw query string, nothing else.
        """
        response_text = self._generate_with_retry(prompt)
        return response_text.strip().replace('"', '').replace('\n', '')

    def analyze_results(self, raw_results):
        """Step 4: Deep Multi-Stage Result Analysis."""
        prompt = f"""
        Perform a deep analysis on the following search snippets. Extract the key academic entities and summarize them individually.
        Format your response as a strictly valid JSON array of objects.
        Each object MUST have exactly these keys:
        - "Title": The name of the paper/article.
        - "Link": The source URL.
        - "Summary": A concise summary of the methodology, dataset, or key findings based on the snippet.
        
        Raw Data:
        {json.dumps(raw_results, indent=2)}
        
        Output ONLY the JSON array. Do not include markdown blocks like ```json.
        """
        text = self._generate_with_retry(prompt, is_json=True)
        text = text.strip()
        
        if text.startswith("```json"): text = text[7:]
        if text.startswith("```"): text = text[3:]
        if text.endswith("```"): text = text[:-3]
            
        structured_data = json.loads(text.strip())
        
        if not structured_data or not isinstance(structured_data, list):
            raise ValueError("LLM returned an empty or invalid JSON array during analysis.")
            
        return structured_data

    def generate_final_answer(self, goal, structured_data):
        """Step 6: Generate strict structured final response."""
        prompt = f"""
        You are an advanced Agentic AI Research Assistant.
        Synthesize the collected data to fulfill the user's objective: "{goal}"
        
        You MUST format your output strictly with the following 7 markdown sections:
        
        ### Executive Summary
        (A brief overview of the gathered intelligence)
        
        ### Research Objective
        (Restatement of the user's goal and your approach)
        
        ### List of Papers
        (A bulleted list of the identified papers with their URLs)
        
        ### Comparison Table
        (A Markdown table comparing the papers on key aspects like Methodology, Focus, or Year)
        
        ### Key Findings
        (Insights and trends discovered from analyzing the papers)
        
        ### Recommendations
        (Which paper the user should read first and why)
        
        ### Future Work
        (Suggested next steps or missing gaps in the current literature)
        
        Analyzed Data:
        {json.dumps(structured_data, indent=2)}
        """
        return self._generate_with_retry(prompt)
