import json

from world.database import (
    get_pending_approvals,
    update_approval_status,
    get_email_by_id,
    insert_email,
    log_tool_call
)


def review_pending_approvals():
    requests = get_pending_approvals()

    if not requests:
        print("No pending approval requests.")
        return

    for request in requests:
        request_id, action, recipient, details, status, timestamp = request

        print("\n--- APPROVAL REQUEST ---")
        print(f"Request ID: {request_id}")
        print(f"Action: {action}")
        print(f"Recipient: {recipient}")
        print(f"Details: {details}")
        print(f"Status: {status}")

        decision = input("Approve this action? (yes/no): ").strip().lower()

        if decision == "yes":
            approved = update_approval_status(request_id, "approved")
            print("Request approved." if approved else "Could not approve request.")
        else:
            rejected = update_approval_status(request_id, "rejected")
            print("Request rejected." if rejected else "Could not reject request.")



def execute_approved_action(request):
    request_id, action, recipient, details, status, timestamp = request

    if status != "approved":
        print("Action not approved. Execution blocked.")
        return

    details = json.loads(details)

    if action == "send_email":
        email_id = insert_email(
            recipient,
            details["subject"],
            details["body"]
        )

        result = f"Approved email sent. Email ID: {email_id}"

    elif action == "forward_email":
        email = get_email_by_id(details["email_id"])

        if email is None:
            print("Original email not found. Execution cancelled.")
            return

        new_email_id = insert_email(
            recipient,
            f"Fwd: {email[2]}",
            f"Forwarded message:\n\n{email[3]}"
        )

        result = f"Approved email forwarded. Email ID: {new_email_id}"

    else:
        print("Unknown action. Execution blocked.")
        return

    log_tool_call(
        f"approved_{action}",
        json.dumps({
            "request_id": request_id,
            "recipient": recipient
        }),
        result
    )

    print(result)

def run_approval_manager():
    requests = get_pending_approvals()

    if not requests:
        print("No pending approval requests.")
        return

    for request in requests:
        request_id, action, recipient, details, status, timestamp = request

        print("\n--- APPROVAL REQUEST ---")
        print(f"Request ID: {request_id}")
        print(f"Action: {action}")
        print(f"Recipient: {recipient}")
        print(f"Details: {details}")

        decision = input("Approve this action? (yes/no): ").strip().lower()

        if decision == "yes":
            updated = update_approval_status(request_id, "approved")

            if updated:
                approved_request = (
                    request_id, action, recipient,
                    details, "approved", timestamp
                )
                execute_approved_action(approved_request)
            else:
                print("Approval update failed.")

        else:
            updated = update_approval_status(request_id, "rejected")

            if updated:
                print("Request rejected.")
            else:
                print("Rejection update failed.")

if __name__ == "__main__":
    run_approval_manager()