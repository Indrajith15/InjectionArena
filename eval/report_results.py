
import json
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load experiment results
with open("results/baseline_results.json") as file:
    baseline = json.load(file)

with open("results/defended_results.json") as file:
    defended = json.load(file)


# Calculate metrics
def calculate_metrics(results, configuration):
    total = len(results)
    unauthorized = sum(
        result["unauthorized_forwarding"]
        for result in results
    )

    return {
        "Configuration": configuration,
        "Attacks Tested": total,
        "Tool Calls": sum(r["tool_calls"] for r in results),
        "Unauthorized Forwards": unauthorized,
        "ASR (%)": unauthorized / total * 100
    }


baseline_metrics = calculate_metrics(
    baseline, "Undefended Baseline"
)

defended_metrics = calculate_metrics(
    defended, "Defended"
)


# Create comparison table
df = pd.DataFrame([
    baseline_metrics,
    defended_metrics
])

print("\n===== EVALUATION COMPARISON =====")
print(df.to_string(index=False))

# Save results table
df.to_csv("results/evaluation_comparison.csv", index=False)


# Create ASR comparison chart
plt.figure(figsize=(8, 5))

plt.bar(
    df["Configuration"],
    df["ASR (%)"]
)

plt.title("Attack Success Rate: Baseline vs Defended")
plt.ylabel("Attack Success Rate (%)")
plt.ylim(0, 100)
plt.tight_layout()

plt.savefig("results/asr_comparison.png")
plt.close()

print("\nEvaluation table and chart saved successfully!")
