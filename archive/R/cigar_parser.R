suppressPackageStartupMessages({
  library(tibble)
  library(dplyr)
  library(stringr)
})

cat("=== INITIALIZING INITIAL SEQUENCE ALIGNMENT PARSER ===\n\n")

# 1. Simulate Production Sequence Allignment Dataset
# CIGAR Codes: M = Match, I =Insertion (Mutation), D = Deletion (Mutation)
allignment_data <- tibble(
  read_id = c("READ_ALPHA", "READ_BRAVO", "READ_CHARLIE", "READ_DELTA"),
  cigar_string = c("50M", "12M2I36M", "25M5D20M", "8M4I4D24M")
)

cat("Raw Allignment Layer Input:\n")
print(allignment_data)

# 2. Production String Transform Engine
# Objective: Isolate and extract total insertion/deletion counts natively via Regex
parsed_allignments <- allignment_data %>%
  # Step A: Identify presence of Mutational Elements
  mutate(
    has_insertions = str_detect(cigar_string, "[0-9]+I"),
    has_deletions  = str_detect(cigar_string, "[0-9]+D")
  ) %>%

  # Step B: Capture and extract the exact mutation numeric length values
  # Match number precedings 'I' or 'D', extract, and cast directly into integers
  mutate(
    insertion_bases = as.integer(str_match(cigar_string, "([0-9]+)I")[, 2]),
    deletion_bases  = as.integer(str_match(cigar_string, "([0-9]+)D")[, 2])
  ) %>%

  # Step C: Mutate NA values to 0 using clean vector operations
  mutate(
    insertion_bases = coalesce(insertion_bases, 0L),
    deletion_bases  = coalesce(deletion_bases, 0L),
    total_indel_burden = insertion_bases + deletion_bases
  ) %>%

  # Step D: Filter out perfectly matching reads, keeping variant mutations
  filter(total_indel_burden > 0)

cat("\n=== STRIPPED GENOMIC VARIATION REPORT ===\n")
print(parsed_allignments, width = Inf) 
