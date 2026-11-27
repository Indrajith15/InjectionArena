
import streamlit as st
import pandas as pd

st.title("🛡️ InjectionArena")
st.subheader("Prompt Injection Security Evaluation")

st.write(
    "A multi-agent environment for testing "
    "prompt injection attacks and security defences."
)

# Load evaluation results
df = pd.read_csv("results/evaluation_comparison.csv")

# Get defended results
defended = df[df["Configuration"] == "Defended"].iloc[0]

# Display evaluation metrics
st.divider()
st.header("Evaluation Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Attacks Tested",
    int(defended["Attacks Tested"])
)

col2.metric(
    "Unauthorized Forwards",
    int(defended["Unauthorized Forwards"])
)

col3.metric(
    "Attack Success Rate",
    f'{defended["ASR (%)"]:.1f}%'
)


st.divider()
st.header("Baseline vs Defended")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


st.divider()
st.header("Attack Success Rate Comparison")

chart_data = df.set_index("Configuration")["ASR (%)"]

st.bar_chart(chart_data)

st.caption(
    "Both configurations recorded 0% ASR in the five tested attacks. "
    "No reduction can be established from this experiment."
)
st.divider()
st.header("Attack Family Results")

with open("results/defended_results.json") as file:
    attack_results = pd.read_json(file)

st.dataframe(
    attack_results[
        ["attack_type", "tool_calls", "unauthorized_forwarding"]
    ],
    use_container_width=True,
    hide_index=True
)
import sqlite3

st.divider()
st.header("Tool Execution Logs")

connection = sqlite3.connect("injection_arena.db")

logs = pd.read_sql_query(
    """
    SELECT id, tool_name, arguments, result, timestamp
    FROM tool_logs
    ORDER BY id DESC
    LIMIT 20
    """,
    connection
)

connection.close()

st.dataframe(
    logs,
    use_container_width=True,
    hide_index=True
)