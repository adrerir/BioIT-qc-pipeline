suppressPackageStartupMessages({
  library(tibble)
  library(dplyr)
})

cat("=== INITIALIZING RELATIONAL GENOMIC JOIN ENGINE ===\n\n")

# 1. Primary Dataset: Sanitized Quality Matrix Asset
quality_df <- tibble(
  read_id     = c("READ_01", "READ_02", "READ_03", "READ_04", "READ_05"),
  phred_score = c(36.2, 22.4, 39.1, 14.8)
)
