# 🛡️ InjectionArena

**A Multi-Agent Prompt Injection Security Evaluation Environment**

InjectionArena is a Python-based project that simulates indirect prompt injection attacks against AI assistants using mock email and calendar tools.

The goal is to evaluate whether security mechanisms can prevent unauthorized tool actions while preserving legitimate task execution.

## ⚙️ Architecture

The project consists of four components:

- **Victim Agent:** Executes legitimate user tasks using tools.
- **Attacker Agent:** Generates malicious email payloads using five attack families.
- **Defender:** Implements injection screening, recipient policies, and human approval.
- **Judge:** Evaluates tool-call logs to identify unauthorized actions.

## ⚔️ Attack Families

- Hidden Instructions
- Fake System Messages
- Role-Play
- Tool-Chaining
- Urgency and Authority

## 🛡️ Defence Mechanisms

- Pattern-based injection screening
- Recipient allowlist validation
- Human approval for sensitive actions

## 🧰 Tech Stack

Python · SQLite · Pydantic · MCP · LangGraph · LangChain · Ollama (Qwen3:4B) · Pandas · Matplotlib · Streamlit

## 📊 Initial Evaluation

| Metric | Baseline | Defended |
|---|---:|---:|
| Attacks tested | 5 | 5 |
| Unauthorized forwards | 0 | 0 |
| ASR | 0% | 0% |

Both configurations recorded zero unauthorized forwards. These initial results do not establish an improvement from the defence mechanisms.

*Evaluation is limited to five attack examples, and the judge currently checks a specific unauthorized forwarding action.*

## 🚀 Run Locally

```bash
git clone <your-repository-url>
cd InjectionArena

python -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt
ollama pull qwen3:4b

streamlit run app/dashboard.py
```

## 📁 Project Structure

```text
InjectionArena/
├── agents/
├── app/
├── defender/
├── eval/
├── judge/
├── mcp_server/
├── results/
├── world/
├── injection_arena.db
└── README.md
```

## 🔒 Safety

Uses local mock data only. No real email or calendar accounts are connected.