import pandas as pd

print("=== INITIALIZING PYTHON DATA SHAPE TRANSFORMATION PIPELINE ===")

# 1. Simulate a Multi-Sample Genomic Expression Dataset (Long Format)
# Identical to data values to R implementation
long_data_dict = {
    "gene_id": ["GADPH","GADPH", "BRCA1", "BRCA1", "TP53", "TP53"],
    "sample_id": ["SAMPLE_01", "SAMPLE_02", "SAMPLE_01", "SAMPLE_02", "SAMPLE_01", "SAMPLE_02"],
    "tpm_value": [1250.4, 1180.2, 14.2, 19.8, 45.6, 38.1]
}

long_df =pd.DataFrame(long_data_dict)
print("Step 1: Raw Long-Format Input Data Frame:")
print(long_df)
print("-" * 50)

# 2. Pivot Long to Wide Format (Pivot wider equivalent)
# .pivot() reshapes the dimensions, and .reset_index() flattens the row labels back to columns
wide_matrix = long_df.pivot(
    index ="gene_id",
    columns = "sample_id",
    values = "tpm_value"
).reset_index()

# Handle missing combinations natively by filling empty slots with zeros
wide_matrix = wide_matrix.fillna(0.0)

print("\nStep 2: Transformed Wide Expression Matrix (Reay for Classisfiers):")
print(wide_matrix)
print("-" * 50)

# 3. Pivot Wide back to Long Format (Pivot Longer/Melt equivalent)
reconstructed_long = wide_matrix.melt(
    id_vars = ["gene_id"],                      # The column that remains fixed as an identifier
    value_vars = ["SAMPLE_01", "SAMPLE_02"],    # The headers that collapse down into rows
    var_name = "sequencing_sample",             # The name of the new collapsed attribute header
    value_name = "expression_tpm"               # The name of the new column stroring the metrics
)

print("\nStep 3: Reconstructed Tidy Long-Format (Ready for Data Visualization):")
print(reconstructed_long)
