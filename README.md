# Agentic AI Analytics Assistant (Autonomous SQL Querying Agent)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-Agentic_AI-green)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-purple)
![Streamlit](https://img.shields.io/badge/Streamlit-Interactive_UI-red)

## 📌 Business Overview

Traditional business analytics dashboards require manual SQL queries or fixed visual filters. This project implements an **Agentic AI Assistant** capable of dynamically interpreting plain English questions, inspecting data warehouse schemas, programmatically generating and executing SQL, self-correcting query syntax errors, and generating executive recommendations.

## 🏗️ Architecture & Agentic Workflow

1. **Natural Language Understanding:** User inputs complex analytics requests via a Streamlit UI.
2. **Schema Inspection Tool (`fetch_schema_tool`):** The AI Agent inspects table DDL schemas to identify primary keys, foreign keys, and metrics.
3. **Autonomous Execution & Self-Correction (`execute_sql_tool`):** Executes queries against SQLite. If an exception occurs, the agent catches the error, reflects, and retries with corrected SQL.
4. **Insight Synthesis:** Translates SQL result sets into structured business recommendations.

## 📁 Repository Structure

```text
agentic-sql-analytics/
├── data/
│   └── enterprise_warehouse.db
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── agent.py
│   └── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Quickstart

### 1. Setup Environment

```bash
git clone [https://github.com/sanjubalasuriya/agentic-sql-analytics.git](https://github.com/sanjubalasuriya/agentic-sql-analytics.git)
cd agentic-sql-analytics
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure API Credentials

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key
```

### 3. Launch Web Application

```bash
streamlit run src/app.py
```
