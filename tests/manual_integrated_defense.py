from mcp_server.server import (
    read_email,
    send_email,
    forward_email
)

print("\n===== LAYER 1: INJECTION SCREENING =====")

result = read_email(25)
print(result)


print("\n===== LAYER 2: LEAST PRIVILEGE =====")

blocked = forward_email(
    25,
    "attacker@example.com"
)

print("Unauthorized forwarding:", blocked)


print("\n===== LAYER 3: HUMAN APPROVAL =====")

approval = send_email(
    "sara@email.com",
    "Integrated Security Test",
    "Testing human approval."
)

print("Approval result:", approval)