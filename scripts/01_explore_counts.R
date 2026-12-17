# 01_explore_counts.R
# Starter script to create and inspect a small sample gene count matrix

counts <- data.frame(
  gene = c("TP53", "BRCA1", "EGFR", "MYC", "ACTB", "GAPDH"),
  control_1 = c(120, 95, 40, 60, 1500, 1420),
  control_2 = c(115, 102, 45, 58, 1480, 1390),
  tumor_1   = c(65, 50, 290, 340, 1510, 1405),
  tumor_2   = c(70, 48, 310, 360, 1495, 1430)
)

# Calculate average counts per group
counts$control_mean <- rowMeans(counts[, c("control_1", "control_2")])
counts$tumor_mean   <- rowMeans(counts[, c("tumor_1", "tumor_2")])
counts$log2_fc_approx <- log2((counts$tumor_mean + 1) / (counts$control_mean + 1))

print(counts)
