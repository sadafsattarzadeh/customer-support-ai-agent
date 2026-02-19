from langchain_google_genai import ChatGoogleGenerativeAI
from tools.tools import get_customer_data, calculate_retention_offer
from rag.vector import retrieve_context
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0.3, api_key=api_key)


def retention_agent(state):

    email = state["customer_email"]

    customer = get_customer_data.invoke(email)

    offer = calculate_retention_offer.invoke({
        "customer_tier": customer["tier"],
        "reason": state["intent"]
    })

    context = retrieve_context(state["user_message"])

    prompt = f"""
Customer message:
{state["user_message"]}

Customer info:
{customer}

Offer:
{offer}

Policy:
{context}

Respond empathetically and offer solution.
"""

    response = llm.invoke(prompt)

    response_text = response.text.strip().lower()

    print(response_text) 

    return {
        "customer_data": customer,
        "retention_offer": offer,
        "retrieved_context": context,
        "response": response_text
    }