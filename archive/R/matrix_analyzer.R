# 1. Verification and Dependency Injection
suppressPackageStartupMessages({
  if (!requireNamespace("tidyverse", quietly = TRUE))  {
    stop("CRITICAL EXCEPTION: Tidyverse not detected. Run install.packages('tidyverse') in R")
  } 
  library(readr)
  library(dplyr)
  library(stringr)
})

# 2. System Profilling: Catch Command-Line Arguments
args <- commandArgs(trailingOnly = TRUE)
if (length(args) < 1) {
  cat("Usage: Rscript matirx_analyzer.R <input_tsv_path> [--export-csv]\n")
  cat("Defaulting to sandbox file: data/quality_matrix.tsv\n\n")
  input_path <- "data/quality_matrix.tsv"
} else {
  input_path <- args[1]
}

# Ensure the file presence before locking RAM
if (!file.exists(input_path)) {
  stop(sprintf("FILE_NOT_FOUND_ERROR: Target input matrix [%s] does not exist.", input_path))
}

cat(sprintf("=== [START PROCESSING] Ingesting Matrix: %s ===\n", input_path))

# 3. Memory-Optimised Data Ingestion
# We enforce column specifications to protect against R autodetect memory footprints spikes
metrics_df <- read_table(
  file = input_path,
  show_col_types = FALSE,
  col_types = cols(
    read_id = col_character(),
    base_position = col_integer(),
    phred_score = col_integer()
  )
)

# 4. Core Tidyverse Data Ops Data Transformation Engine
# Objective: Extract subset of high-quality sequences where the mean phred >= 28,
# then reshape metrics to monitor specific performance parameters.
transformed_df <- metrics_df %>%

  # Arrange sequence chronologically timeline per read
  arrange(read_id, base_position) %>%

  # Group data by each unique read sequence molecule
  group_by(read_id) %>%
  
  # Calculate metrics using specific positional criteria per group
  summarise(
    avg_phred = mean(phred_score, na.rm = TRUE),
    
    # Dynamic boudaries: Extract the first and final values in the vector sequence
    Pos_Start = first(phred_score),
    Pos_End = last(phred_score),

    # Audit trail metric: track the true length of this specific read fragment
    read_length = n(),

    .groups = "drop"
  ) %>%

  # Row Filter: Drop low-performance reads (Phred < 28)
  filter(avg_phred >= 28.0) %>%

  # Column Mutation: Quantify degradation delta across the sequencing run length
  # (evaluating divergence between early read chemistry and late cycle decay)
  mutate(cycle_decay_delta = Pos_Start - Pos_End) %>%

  # Structural Vector Sort: Heaviest decay flags bubbling to the apex
  arrange(desc(cycle_decay_delta)) 

# 5. Continuous Integration Output Reports
cat("\n=== TRANSFORMATION COMPLETED SUMMARY ===\n")
print(head(transformed_df, n = 10))

# 6. Optional CSV Production Delivery Handshake
if ("--export-csv" %in% args) {
  write_csv(transformed_df, "data/quality_filtered_report.csv")
  cat("\n[EXPORT SUCCESS]: Filtered metrics matrix written directly to data/quality_filtered_report.csv")
}


