library(testthat)
library(dplyr)
library(tidyr)
library(forcats)

test_that("Biologically chromosome ordering places chr2 before chr10", {
  mock_df <- tibble(
    chromosome  = c("chr10", "chr1", "chr2"),
    phred_score = c(30.0, 35.0, 32.0)
  )

  ordered_df <- mock_df %>%
    mutate(chromosome = fct_relevel(chromosome, "chr1", "chr2", "chr10")) %>%
    arrange(chromosome)

  expect_equal(as.character(ordered_df$chromosome), c("chr1", "chr2", "chr10"))
})

test_that("Missing Phred scores are dropped accurately without altering valid rows", {
  mock_df <- tibble(
    read_id     = c("R1", "R2", "R3"),
    phred_score = c(38.0, NA, 29.5)
  )

  cleaned_df <- mock_df %>% drop_na(phred_score)

  expect_equal(nrow(cleaned_df), 2)
  expect_false(any(is.na(cleaned_df$phred_score)))
})


test_that("Cohort mean aggregation logic", {
  mock_df <- tibble(
    phenotype   = c("Resistant", "Resistant", "Sensitive"),
    phred_score = c(30.0, 40.0, 25.0)
  )
  
  governed_df <- mock_df %>%
    mutate(
      phenotype = fct_infreq(phenotype)
    )

  summary_df <- governed_df %>%
    group_by(phenotype) %>%
    summarise(
      total_reads = n(),
      mean_phred  = round(mean(phred_score, na.rm = TRUE), 3),
      .groups     = "drop"
    ) %>%
    arrange(phenotype)

    expect_equal(summary_df$mean_phred[summary_df$phenotype == "Resistant"], 35.0)
    expect_equal(summary_df$mean_phred[summary_df$phenotype == "Sensitive"], 25.0)
})
