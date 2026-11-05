suppressPackageStartupMessages({
  library(tibble)
  library(dplyr)
  library(tidyr)
})

cat("=== INITIALIZING DATA SHAPE TRANSFORMATION PIPELINE ===\n\n")

# 1. Simulate a Multi-Sample Genomic Expression Dataset (Long Format)
# This mimics raw sequencing quantification rows coming out of a database stream.
long_genomic_data <- tibble(
  gene_id = c("GADPH", "GADPH", "BRCA1", "BRCA1", "TP53", "TP53"),
  sample_id = c("SAMPLE_01", "SAMPLE_02", "SAMPLE_01", "SAMPLE_02", "SAMPLE_01", "SAMPLE_02"),
  tpm_value = c(1250.4, 1180.2, 14.2, 19.8, 45.6, 38.1)
)

cat("STEP 1: Raw Long-Format Input Data Stream:\n")
print(long_genomic_data)

# 2. Pivot Long to Wide Format (Pivot Wider)
# Objective: Convert rows into column to build a standard sample expression matrix.
wide_matrix <- long_genomic_data %>%
  pivot_wider(
    names_from = sample_id,   # Cells values in this column  become new header names
    values_from = tpm_value, # Cell values it this column fill the matrix grid
    values_fill = 0.0         #  If a gene is missing in a sample, fill with zero instead of NA
  )

cat("\nStep 2: Transformed Wide Expression Matrix (Ready for Classifiers):\n")
print (wide_matrix)

# 3. Pivot Wide back to Long Format (Pivot Longer)
# Objective: Melt columns back into stacked tidy rows (Perfect for ggplot2 visualtization)
reconstructed_long <- wide_matrix %>%
  pivot_longer(
    cols = starts_with("SAMPLE_"),   # Target all sample columns dynamically using a prefix hook
    names_to = "sequencing_sample",  # Collapse headers back into a single attribute column
    values_to = "expression_tpm"     # Collapse grid values back into a single metric column
  )

cat("\nStep 3: Reconstructed Tidy Long-Format (Ready for Data Visualization):\n")
print(reconstructed_long, width = Inf)  
