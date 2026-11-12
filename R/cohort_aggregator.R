suppressPackageStartupMessages({
  library(tibble)
  library(dplyr)
  library(forcats)
})

cat("=== INTIALIZING COHORT POPULATION COHORT AGGREGATOR ===\n\n")


# 1. Simulate Multi-Patient Genomic Variant Dataset
variant_cohort <- tibble(
  read_id = paste0("READ_", 1:10),
  phenotype   = c("Resistant", "Sensitive", "Resistant", "Resistant", "Sensitive", "Sensitive", "Resistant", "Sensitive", "Resistant", "Sensitive"),
  chromosome  = c("chr1", "chr2", "chr10", "chr1", "chr10", "chr2", "chr1", "chr1", "chr2", "chr10"),
  phred_score = c(38.5, 29.0, 34.2, 40.1, 31.5, 27.8, 36.9, 33.4, 30.2, 35.0),
  indel_count = c(2L, 0L, 4L, 1L, 1L, 0L, 3L, 0L, 2L, 1L)
)

# 2. Factor Governance via forcats
# Problem: Standard alphabetical sorting puts "chr10" before "chr2".
# Solution: Convert to an explicit ordered factor to preserve biolgical order and save RAM.
governed_cohort <- variant_cohort %>%
  mutate(
    chromosome = fct_relevel(chromosome, "chr1", "chr2", "chr10"),
    phenotype  = fct_infreq(phenotype) # Orders factor levels by highest frequency
  )

# 3. Multi-Variable Population Aggregation
# Group by TWO categorical layers concurrently and calculate summary vectors
cohort_summary <- governed_cohort %>%
  group_by(phenotype, chromosome) %>%
  summarise(
    total_reads    = n(),
    mean_phreds    = round(mean(phred_score, na.rm = TRUE), 2),
    sd_phreds      = round(sd(phred_score, na.rm = TRUE), 2),
    max_indel_load = max(indel_count, na.rm = TRUE),
    .groups        = "drop" # Always drop grouping metadata after summarising to prevent downstream bugs
  ) %>%
  arrange(phenotype, chromosome)

cat("=== COHORT SUMMARY MATRIX (BIOLOGICALLY ORDERED) ===\n")
print(cohort_summary, width = Inf)
