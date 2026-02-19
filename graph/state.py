from typing import TypedDict, Optional, Dict

class ChatState(TypedDict):

    user_message: str

    customer_email: Optional[str]

    customer_data: Optional[Dict]

    intent: Optional[str]

    retention_offer: Optional[Dict]

    retrieved_context: Optional[str]

    response: Optional[str]

    confirmed_cancellation: Optional[bool]