\# Customer Support AI Agent



\*\*AI-powered multi-agent customer support system using LangChain and Retrieval-Augmented Generation (RAG).\*\*



---



\## Features



\### Multi-Agent Framework

\- \*\*Greeter \& Orchestrator:\*\* Identifies customer intent and routes them to the right agent.  

\- \*\*Problem Solver:\*\* Offers retention strategies (discounts, payment pauses, replacements).  

\- \*\*Processor:\*\* Handles cancellations and updates customer accounts.  



\### Tool Integration

\- `get\_customer\_data(email)` – Fetches customer profile from CSV.  

\- `calculate\_retention\_offer(tier, reason)` – Generates personalized offers using business rules.  

\- `update\_customer\_status(customer\_id, action)` – Logs account changes and cancellations.  



\### RAG Implementation

\- Retrieves relevant information from company policy documents (Return Policy, Care+ Benefits, Tech Support Guide).  

\- Ensures accurate and context-aware responses.  



\### LLM Integration

\- Uses Google Gemini with structured prompts for consistent responses.  



\### Workflow Management

\- LangChain/LangGraph orchestrates agent communication and state management.  

\- Handles error recovery and fallback routing.  



---



\## Getting Started



1\. \*\*Clone the repository\*\*  



cd customer-support-ai-agent

Create a virtual environment:

python -m venv venv

Activate the environment:

Windows:

venv\\Scripts\\activate

Linux/Mac:

source venv/bin/activate

Install requirements:

pip install -r requirements.txt

Run the project:

python app.py

