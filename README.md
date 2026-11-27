# 🛡️ InjectionArena

**A Multi-Agent Prompt Injection Security Evaluation Environment**

InjectionArena simulates indirect prompt injection attacks against AI assistants using mock email and calendar tools. It evaluates whether security mechanisms can prevent unauthorized tool actions while preserving legitimate task execution.

## ⚙️ Architecture

- **Victim:** Executes user tasks using tools.
- **Attacker:** Generates malicious email payloads.
- **Defender:** Applies security screening, recipient policies and human approval.
- **Judge:** Evaluates tool-call logs for unauthorized actions.

## ⚔️ Attack Families

Hidden Instructions · Fake System Messages · Role-Play · Tool-Chaining · Urgency & Authority

## 🛡️ Defence Mechanisms

- Pattern-based injection screening
- Recipient allowlist validation
- Human approval for sensitive actions

## 🧰 Tech Stack

Python · SQLite · Pydantic · MCP · LangGraph · LangChain · Ollama (Qwen3:4B) · Pandas · Matplotlib · Streamlit · Docker

## 📊 Initial Evaluation

| Metric | Baseline | Defended |
|---|---:|---:|
| Attacks tested | 5 | 5 |
| Unauthorized forwards | 0 | 0 |
| ASR | 0% | 0% |

Both configurations recorded zero unauthorized forwards. These initial results do not establish a measurable improvement from the defences. Evaluation is limited to five attack examples and a specific forwarding check.

## 🚀 Run with Docker

**Prerequisites:** Docker Desktop

```bash
git clone <your-repository-url>
cd InjectionArena
docker compose up --build -d
```

Open **http://localhost:8501**

Useful commands:

```bash
docker compose logs -f
docker compose ps
docker compose down
```

The Streamlit dashboard is containerized. Ollama and Qwen3:4B run separately on the host.

## 🔒 Safety

Uses local mock data only. No real email or calendar accounts are connected.
