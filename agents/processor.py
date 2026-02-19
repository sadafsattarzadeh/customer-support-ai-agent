from tools.tools import update_customer_status
from tools.tools import get_customer_data
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", api_key=api_key)


def processor_agent(state):
    email = state.get("customer_email")
    
    if not email:
        return {"response": "Customer email not provided."}

    customer = get_customer_data.invoke({"email": email})

    if "error" in customer:
        return {"response": "Customer not found."}
    
    customer_id = str(customer.get("customer_id", "unknown"))

    update_customer_status.invoke({
        "customer_id": customer_id,
        "action": "cancelled"
    })

    state["confirmed_cancellation"] = True

    return {"response": "Your subscription has been successfully cancelled."}