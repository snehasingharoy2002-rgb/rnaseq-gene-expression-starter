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
counts["log2_fc_approx"] = np.log2((counts["tumor_mean"] + 1) / (counts["control_mean"] + 1))

print(counts)
