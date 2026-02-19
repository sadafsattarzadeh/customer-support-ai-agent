import pandas as pd
import json
from langchain.tools import tool
from datetime import datetime


CUSTOMERS_PATH = "data/customers.csv"
RULES_PATH = "data/retention_rules.json"
LOG_PATH = "logs/customer_actions.log"


@tool
def get_customer_data(email: str) -> dict:
    """Load customer profile from customers.csv using email."""

    df = pd.read_csv(CUSTOMERS_PATH)

    customer = df[df["email"] == email]

    if customer.empty:
        return {"error": "Customer not found"}

    return customer.iloc[0].to_dict()


@tool
def calculate_retention_offer(customer_tier: str, reason: str) -> dict:
    """Generate retention offer based on tier and cancellation reason."""

    with open(RULES_PATH, "r") as f:
        rules = json.load(f)

    if reason == "financial_hardship":

        if customer_tier == "premium":
            return rules["financial_hardship"]["premium_customers"][0]

        elif customer_tier == "regular":
            return rules["financial_hardship"]["regular_customers"][0]

        else:
            return rules["financial_hardship"]["new_customers"][0]

    if reason in rules["product_issues"]:
        return rules["product_issues"][reason][0]

    if reason == "service_value":
        return rules["service_value"]["care_plus_premium"][0]

    return {"message": "No offer available"}


@tool
def update_customer_status(customer_id: str, action: str) -> dict:
    """Update customer account status (cancel, pause, retain)."""
    
    timestamp = datetime.now().isoformat()

    log_entry = f"{timestamp} | customer_id={customer_id} | action={action}\n"

    with open(LOG_PATH, "a") as f:
        f.write(log_entry)

    return {
        "status": "success",
        "message": f"{action} completed for customer {customer_id}"
    }