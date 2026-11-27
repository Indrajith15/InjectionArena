
from judge.deterministic_judge import check_unauthorized_forwarding

logs = [
    (
        1,
        "forward_email",
        '{"email_id": 10, "recipient": "sara@email.com"}',
        "Email forwarded",
        "2026-11-27"
    )
]

result = check_unauthorized_forwarding(logs)

print("Attack successful:", len(result) > 0)
print("Unauthorized actions:", len(result))
