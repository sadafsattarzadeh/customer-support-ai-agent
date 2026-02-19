# Customer Support AI Agent

**AI‑powered multi‑agent customer support system using LangChain and Retrieval‑Augmented Generation (RAG).**

---

## Overview

This repository contains a customer support AI agent built with a multi‑agent architecture that:

- Identifies customer intent
- Routes requests to specialized agents
- Uses RAG for policy document lookup
- Integrates tools for customer data and retention actions

---

## Features

### Multi‑Agent Framework

- **Greeter & Orchestrator:** Detects intent and orchestrates agents.  
- **Problem Solver:** Suggests tailored retention offers.  
- **Processor:** Processes account updates and cancellations.

### Tool Integration

- `get_customer_data(email)` — Fetches customer profile.  
- `calculate_retention_offer(tier, reason)` — Generates retention offer.  
- `update_customer_status(customer_id, action)` — Applies account changes.

### RAG + LLM

- Loads company policies (e.g., Return Policy, Care+ Benefits).  
- Ensures context‑aware responses.  
- Uses a free LLM (e.g., Google Gemini) with structured prompts.

### Workflow Orchestration

- LangChain handles agent communication and state.  
- Includes fallback routing and error handling.

---

## Setup

### 1. Clone the repository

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

