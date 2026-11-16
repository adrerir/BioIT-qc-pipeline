suppressPackageStartupMessages({
  library(tibble)
  library(dplyr)
  library(forcats)
  library(ggplot2)
})

cat("=== INITIALIZING HEADLESS DIAGNOSTIC PLOTTER ===\n")

# 1. Simulate Multi-Patient Genomic Variant Dataset
variant_cohort <- tibble(
  read_id     = paste0("READ_", 1-10),
  phenotype   = c("Resistant", "Sensitive", "Resistant", "Resistant", "Sensitive", "Sensitive", "Resistant", "Sensitive", "Resistant", "Sensitive"),
  chromosome  = c("chr1", "chr2", "chr10", "chr1", "chr10", "chr2", "chr1", "chr1", "chr2", "chr10"), 
  phred_score = c(38.5, 29.0, 34.2, 40.1, 31.5, 27.8, 36.9, 33.4, 30.2, 35.0),
  indel_count = c(2L, 0L, 4L, 1L, 1L, 0L, 3L, 0L, 2L, 1L)
) %>%
  mutate(
    chromosome = fct_relevel(chromosome, "chr1", "chr2", "chr10")
  )

# 2. Construct the ggplot2 Object in Memory (Zero GUI rendering)
qc_plot <- ggplot(variant_cohort, aes(x = chromosome, y = phred_score, fill = phenotype)) + 
  # Add boxplot distribution layer 
  geom_boxplot(alpha = 0.7, outlier.shape = NA) +
  # Overlay individual read data points with slight horizontal jitter
  geom_jitter(width = 0.15, size = 2.5, alpha = 0.9) +
  # Add a clinical quality control threshold at Phred 30
  geom_hline(yintercept = 30.0, linetype = "dashed", color = "red", linewidth = 0.8) +
  # Apply clean, publication-ready styling and labels
  theme_bw() +
  labs(
    title         = "Sequencing Qualiy Distribution by Chromosome and Phenotype",
    subtitle      = "Red dashed line indicates minimum clinical Q30 threshold",
    x             = "Target Chromosome (Biological Ordered)",
    y             = "Mean Phred Quality Score",
    fill          = "Clinical Phenotype"
  )

# 3. Headless Disk Export  via ggsave()
output_file <- "results/cohort_phred_qc.png"
ggsave(
  filename = output_file,
  plot     = qc_plot,
  width    = 8,
  height   = 5,
  dpi      = 300,
  bg       = "white"
)

# 4. File System Verification Guardrail
if (file.exists(output_file)) {
  file_save_kb <- round(file.info(output_file)$size / 1024, 2)
  cat(sprintf("[EXPORT SUCCESS]: Rendered %s (%.2f KB) headlessly.\n", output_file, file_save_kb))
} else {
  stop("CRITICAL_RENDER_ERROR: Failed to write diagnostic PNG to disk.")
}


