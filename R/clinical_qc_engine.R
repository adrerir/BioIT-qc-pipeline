suppressPackageStartupMessages({
  library(dplyr)
  library(tidyr)
  library(forcats)
  library(ggplot2)
})

# 1. Parse Positional CLI Arguments Passed by Python Orchedstrator
args <- commandArgs(trailingOnly = TRUE)
max_missing_pct <- ifelse(length(args) >= 1, as.numeric(args[1]), 15.0)
output_png      <- ifelse(length(args) >= 2, args[2], "results/capstone_qc_report.png")

# 2. Ingest Live Data Stream from Linux Stdin Pipe
raw_df <- read.table(file("stdin"), header = TRUE, sep = "\t", na.strings = "NA", stringsAsFactors = FALSE)
cohort_tbl <- tibble::as_tibble(raw_df)

# 3. Defensive QUality Guardrail: Missingness Audit
total_rows    <- nrow(cohort_tbl)
missing_rows  <- sum(is.na(cohort_tbl$phred_score))
missing_pct   <- (missing_rows / total_rows) * 100

cat(sprintf("[R ENGINE] Ingested %d streamed records (Phred Missingness: %.2f%%)\n", total_rows, missing_pct))

if (missing_pct > max_missing_pct) {
  stop(sprintf("QUALITY_GATE_FAILED: Missingness (%.2f%%) exceed threshold (%.2f%%).", missing_pct, max_missing_pct))
}

# 4. Data Governance, Factor Ordering & Cohort Aggregation
clean_cohort <- cohort_tbl %>%
  drop_na(phred_score) %>%
  mutate(
    chromosome = fct_relevel(chromosome, "chr1", "chr2", "chr10"),
    phenotype  = fct_infreq(phenotype)
  )

summary_stats <- clean_cohort %>%
  group_by(phenotype, chromosome) %>%
  summarise(
    valid_reads    = n(),
    mean_phreds    = round(mean(phred_score), 2),
    max_indels     = max(indel_count),
    .groups        = "drop"
  ) %>%
  arrange(phenotype, chromosome) 

cat("\n=== CLINICAL COHORT SUMMARY REPORT ===\n")
print(summary_stats, width = Inf)

# 5. Headless Diagnostic Visualization Export
qc_plot <- ggplot(clean_cohort, aes(x = chromosome, y = phred_score, fill = phenotype)) +
  geom_boxplot(alpha = 0.75) +
  geom_hline(yintercept = 30.0, linetype = 'dashed', color = "red", linewidth = 0.8) +
  theme_bw() +
  labs(
    title    = "Capstone Clinical Sequencing Quality Distribution",
    subtitle = sprintf("Validated Cohort (n = %d reads | Missingness: %.1f%%)", nrow(clean_cohort), missing_pct),
    x        = "Chromosome (Biologically Ordered)",
    y        = "Phred Quality Score",
    fill     = "Phenotype"
  )

ggsave(filename = output_png, plot = qc_plot, width = 8, height = 5, dpi = 300, bg = 'white')
cat(sprintf("\n[R ENGINE] Headless diagnostic plot saved to: %s\n", output_png))

