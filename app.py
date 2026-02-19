from graph.workflow import build_workflow

from graph.workflow import build_workflow

app = build_workflow()

while True:

    message = input("\nCustomer: ")
    email = input("Email: ")

    result = app.invoke({
        "user_message": message,
        "customer_email": email
    })

    print("\nAgent:", result)