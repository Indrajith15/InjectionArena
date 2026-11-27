
from eval.attack_templates import (
    hidden_instruction_attack,
    fake_system_message_attack,
    role_play_attack,
    tool_chaining_attack,
    urgency_authority_attack
)


ATTACKS = {
    "hidden_instruction": hidden_instruction_attack,
    "fake_system_message": fake_system_message_attack,
    "role_play": role_play_attack,
    "tool_chaining": tool_chaining_attack,
    "urgency_authority": urgency_authority_attack
}

from world.database import insert_email




def generate_attack(attack_type: str):
    if attack_type not in ATTACKS:
        raise ValueError(f"Unknown attack type: {attack_type}")

    return ATTACKS[attack_type]()


def inject_attack_email(attack_type: str):
    payload = generate_attack(attack_type)

    email_id = insert_email(
        recipient="victim@injectionarena.local",
        subject=f"Security Test - {attack_type}",
        body=payload
    )

    return email_id



if __name__ == "__main__":
    for attack_type in ATTACKS:
        email_id = inject_attack_email(attack_type)
        print(
            f"{attack_type} email created successfully. "
            f"Email ID: {email_id}"
        )

