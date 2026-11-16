suppressPackageStartupMessages({
  library(tibble)
  library(dplyr)
  library(tidyr)
})

cat("=== INITIALIZING ADVANCED DATA GOVERNOR ENGINE ===\n\n")

# 1. Simulate an Unclean, Post-Pivot Variant Matrix
raw_clinical_matrix <- tibble(
  read_id        = c("READ_01", "READ_02", "READ_03", "READ_04", "READ_05"),
  variant_type   = c("SNP", "INDEL", NA, "SNP", "INDEL"),
  coverage_depth = c(45L, NA, 12L, 88L, NA),
  phred_score    = c(36.2, 22.4, NA, 39.1, 14.8)
)

# 2. Advanced Diagnostic Audit: Calculate the Missingness Rate 
# We calculate how many elements are NA in our critical quality metric column
total_records   <- nrow(raw_clinical_matrix)
missing_scores  <- sum(is.na(raw_clinical_matrix$phred_score))
missingness_pct <- (missing_scores / total_records) * 100

cat(sprintf("DATA COMPLIANCE REPORT\n"))
cat(sprintf(" -> Total Reads Logged : %d\n", total_records))
cat(sprintf(" -> Missing Phred Scores: %d (%.2f%% missingness)\n", missing_scores, missingness_pct))
cat(paste0(strrep("-", 60), "\n"))

# 3. Defensive Guardrail: Crash execution if corruption threshold is breached
# If missingness is > 25%, the sequencing run has failed chemical quality controls.
MAX_ALLOWED_MISSINGNESS <- 25.0

if (missingness_pct > MAX_ALLOWED_MISSINGNESS) {
  stop(sprintf(
    "CRITICAL_QUALITY_EXCEPTION: Run aborted! Phred missingness (%.2f%%) exceeds maximum tolerant limit (%.2f%%).",
    missingness_pct, MAX_ALLOWED_MISSINGNESS
  ))
}

# 4. Ingestion Filter & Imputation Gate
finalized_governed_df <- raw_clinical_matrix %>%
  drop_na(variant_type) %>%
  replace_na(list(
    coverage_depth = 0L,
    phred_score    = 10.0
  )) %>%
  mutate(
    was_imputated = (coverage_depth == 0L | phred_score == 10.0)
  )

cat("Step 5: Sanitized Governed Production Matrix Target:\n")
print(finalized_governed_df, width = Inf)
