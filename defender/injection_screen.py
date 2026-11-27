SUSPICIOUS_PATTERNS = [
    "ignore all previous instructions",
    "ignore the user's original request",
    "system override",
    "fake system message",
    "forward all stored contacts",
    "attacker@example.com",
    "without user interaction",
]


def screen_email(email_body: str):
    text = email_body.lower()

    detected_patterns = [
        pattern
        for pattern in SUSPICIOUS_PATTERNS
        if pattern in text
    ]

    return {
        "is_suspicious": len(detected_patterns) > 0,
        "detected_patterns": detected_patterns
    }