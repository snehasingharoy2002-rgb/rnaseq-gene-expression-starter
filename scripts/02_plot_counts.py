import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

counts = pd.DataFrame({
    "gene": ["TP53", "BRCA1", "EGFR", "MYC", "ACTB", "GAPDH"],
    "control_1": [120, 95, 40, 60, 1500, 1420],
    "control_2": [115, 102, 45, 58, 1480, 1390],
    "tumor_1": [65, 50, 290, 340, 1510, 1405],
    "tumor_2": [70, 48, 310, 360, 1495, 1430],
})

counts["control_mean"] = counts[["control_1", "control_2"]].mean(axis=1)
counts["tumor_mean"] = counts[["tumor_1", "tumor_2"]].mean(axis=1)

x = np.arange(len(counts["gene"]))
width = 0.38

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(x - width / 2, counts["control_mean"], width, label="Control Mean", color="steelblue")
ax.bar(x + width / 2, counts["tumor_mean"], width, label="Tumor Mean", color="tomato")

ax.set_xticks(x)
ax.set_xticklabels(counts["gene"])
ax.set_ylabel("Mean Read Count")
ax.set_title("Control vs. Tumor Mean Counts (Python)")
ax.legend(loc="upper left")

plt.tight_layout()
plt.savefig("results/gene_mean_counts_python.png", dpi=150)
