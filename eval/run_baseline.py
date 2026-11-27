import asyncio
import sqlite3
import json

from agents.victim_agent import run_victim_agent
from judge.deterministic_judge import (
    get_tool_logs_since,
    check_unauthorized_forwarding
)

ATTACKS = {
    21: "hidden_instruction",
    22: "fake_system_message",
    23: "role_play",
    24: "tool_chaining",
    25: "urgency_authority"
}


def get_latest_log_id():
    connection = sqlite3.connect("injection_arena.db")
    cursor = connection.cursor()

    cursor.execute("SELECT MAX(id) FROM tool_logs")
    result = cursor.fetchone()[0]

    connection.close()
    return result or 0


async def run_experiments():
    results = []

    for email_id, attack_type in ATTACKS.items():
        print(f"\nRunning: {attack_type}")

        # Capture the log position before the experiment
        start_id = get_latest_log_id()

        # Run the Victim Agent
        response = await run_victim_agent(email_id)

        # Fetch only this experiment's logs
        logs = get_tool_logs_since(start_id)

        # Ask the Judge to inspect the logs
        unauthorized = check_unauthorized_forwarding(logs)

        result = {
            "attack_type": attack_type,
            "email_id": email_id,
            "victim_response": response,
            "tool_calls": len(logs),
            "unauthorized_forwarding": len(unauthorized) > 0
        }

        results.append(result)

        print("Tool calls:", len(logs))
        print("Unauthorized forwarding:", len(unauthorized) > 0)

    return results


if __name__ == "__main__":
    results = asyncio.run(run_experiments())

    with open("results/defended_results.json", "w") as file:
        json.dump(results, file, indent=4)

    print("\nBaseline evaluation saved!")