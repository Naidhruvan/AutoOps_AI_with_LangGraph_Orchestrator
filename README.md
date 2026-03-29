# 🤖 AutoOps AI: Multi-Agent Onboarding Engine
AutoOps AI is a fault-tolerant, agentic workflow designed to automate enterprise onboarding. Built with LangGraph, it features a self-healing loop where a Recovery Agent automatically manages API failures without human intervention.

# 🧠 The Agentic Architecture
Unlike linear scripts, this engine uses a cyclic graph:

Planner Agent: Analyzes input and generates a structured execution plan.

Executor Agent: Performs tasks (Email, Jira, Buddy Assignment) using mock enterprise tools.

Orchestrator (Logic): Monitors the state. If a task fails, it routes the workflow to the Recovery Agent.

Recovery Agent: Implements a "Retry-with-Backoff" strategy. If a task fails 3 times, it escalates the state to Escalated.

# 🛠️ Tech Stack
Orchestration: LangGraph (Stateful Multi-Agent Runtime)

LLM: OpenAI GPT-4o / Gemini 1.5 Flash

API Framework: FastAPI

UI/Dashboard: Streamlit

Language: Python 3.10+

# 🚀 Quick Start
1. Installation
git clone https://github.com/your-username/autoops-ai.git
cd autoops-ai
pip install -r requirements.txt
2. Environment Variables
Set your API key in your terminal:


# Windows
$env:OPENAI_API_KEY="your-key-here"

# Mac/Linux
export OPENAI_API_KEY="your-key-here"
3. Run the Engine
Open two terminal windows:

Terminal 1: Backend (FastAPI)


uvicorn app.main:app --reload --port 8000
Terminal 2: Frontend (Streamlit)


streamlit run ui/streamlit_app.py
📂 Project Structure
app/core/state.py: Defines the shared memory (State) of the agents.

app/agents/orchestrator.py: The "Brain" containing the LangGraph logic.

app/agents/tools.py: Simulated Enterprise APIs (includes random failure logic).

app/main.py: FastAPI endpoints to trigger the agents.

ui/streamlit_app.py: Interactive dashboard and audit log viewer.

📈 Demo Scenario
In the current version, the Jira API is programmed to fail 70% of the time. When you run the workflow, you will see the Recovery Agent in the Audit Logs attempting to fix the connection, demonstrating true autonomous behavior.
