import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

# Add project root directory to sys.path dynamically
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

from src.database import get_db_schema, execute_sql_query
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

load_dotenv()

# Define Custom Agent Tools
@tool
def fetch_schema_tool() -> str:
    """Fetches the database schema including table names, columns, and data types."""
    return get_db_schema()

@tool
def execute_sql_tool(query: str) -> str:
    """Executes a SQL SELECT query against the enterprise SQLite warehouse."""
    result = execute_sql_query(query)
    return json.dumps(result)

tools = [fetch_schema_tool, execute_sql_tool]

# Initialize LLM with Tool Calling
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).bind_tools(tools)

SYSTEM_PROMPT = """
You are an expert Data Science & Analytics AI Agent.
Your role is to answer business questions by querying an enterprise SQLite warehouse.

Guidelines:
1. Always start by inspecting the database schema using `fetch_schema_tool` if you are unsure of column names or table relationships.
2. Formulate clean, optimized SQLite queries.
3. Use `execute_sql_tool` to run your query.
4. IF THE QUERY FAILS WITH AN ERROR: Analyze the error message, correct your SQL, and re-run `execute_sql_tool`.
5. Once you receive valid results, provide a concise business answer with executive insights and include the final working SQL query in a markdown code block.
"""

def run_agentic_query(user_question: str):
    """Executes an agent loop to process user questions with self-correction capabilities."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_question}
    ]
    
    # Reasoning Loop (Max 5 iterations)
    for _ in range(5):
        response = llm.invoke(messages)
        messages.append(response)

        # If LLM requests tool execution
        if response.tool_calls:
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                args = tool_call["args"]
                
                if tool_name == "fetch_schema_tool":
                    output = fetch_schema_tool.invoke({})
                elif tool_name == "execute_sql_tool":
                    output = execute_sql_tool.invoke(args)
                else:
                    output = "Tool not found."
                
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "content": str(output)
                })
        else:
            # Agent finished reasoning and produced final response
            return response.content

    return "Agent reached maximum execution steps without resolving the query."