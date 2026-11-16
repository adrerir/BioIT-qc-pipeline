suppressPackageStartupMessages({
  library(dplyr)
  library(stringr)
})

# 1. Catch system command line arguments explicitly by position
args <- commandArgs(trailingOnly = TRUE)

if (length(args) >= 2) {
  input_path <- args[1]
  burden_limit <- as.integer(args[2])
} else {
  input_path <- "data/mock_alignments.tsv"
  burden_limit <- 10L
}

cat(sprintf("=== INFRASTRUCTURE LAYER ACTIVE ===\nParsing Stream...(Min Burden Filter: >= %d)\n", burden_limit))

# 2. Upgraded Stdin Hook: Automatically adapts to any tab/space layout variation
if (input_path == "-") {
  # Leaving sep unassigned or using the default allow R to auto-select mixed spaces and tabs
  raw_matrix <- read.table(file("stdin"), header = TRUE, stringsAsFactors = FALSE)
} else {
  raw_matrix <- read.table(input_path, header = TRUE, stringsAsFactors = FALSE)
}

# 3. Convert directly to a clean processing tibble for data ops mapping
alignment_stream <- tibble::as_tibble(raw_matrix)


# 4. Advanced Global Extractor Architecture
extract_indel_sum <- function(cigar_vector, mutation_letter) {
  pattern <- paste0("([0-9]+)", mutation_letter) 
  matches <- str_extract_all(cigar_vector, pattern)
  total_counts <- sapply(matches, function(x) {
    if (length(x) == 0) return (0L)
    sum(as.integer(str_remove(x, mutation_letter)), na.rm = TRUE)
  })
  return(total_counts)
}

# 5. Core Tidyverse Mutation Filter
processed_metrics <- alignment_stream %>%
  mutate(
    insertion_count = extract_indel_sum(cigar_string, "I"),
    deletion_count  = extract_indel_sum(cigar_string, "D"),
    total_indel_burden = insertion_count + deletion_count
  ) %>%
filter(total_indel_burden >= burden_limit) %>%
arrange(desc(total_indel_burden))

# 6. Force Unwrapped Terminal Visualization
cat("\n=== HIGH BURDEN MUTATION MATRIX REPORT ===\n")
processed_metrics %>%
  as.data.frame() %>%
  head(n = 10) %>%
  print()
	
