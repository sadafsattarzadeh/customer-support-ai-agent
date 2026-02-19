from langchain_google_genai import ChatGoogleGenerativeAI
from graph.state import ChatState
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0, api_key=api_key)


def greeter_agent(state: ChatState):

    message = state["user_message"]

    prompt = f"""
Classify intent:

Message: {message}

Options:
financial_hardship
overheating
battery_issues
service_value
technical_support
billing
confirmed_cancellation

Return only intent name.
"""

    response = llm.invoke(prompt)

    intent = response.text.strip().lower()

    print("Detected intent:", intent) 

    return {
        "intent": intent,
        "agent": "greeter"
    }