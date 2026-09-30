
import sys

def stream_fastq_file(file_path):
    """Safely opens a physical file path and yields line one-by-one."""
    try:
        with open(file_path, "r") as genomic_file:
            for line in genomic_file:
                cleaned_line = line.strip().upper()
                if not cleaned_line:
                    continue # Skip structural blank space defensively
                yield cleaned_line
    except FileNotFoundError:
        print(f"[FATAL ERROR] The requested target files was not found at: {file_path}")
        sys.exit(1)

def run_isolated_pipeline():
    print("=== RUNNING DAY 3 EXCEPTIO-ISOLATED DATA RUN ===")
    target_file = "/tmp/live_sequences.txt"

    # Initialize pointer
    data_stream = stream_fastq_file(target_file)

    print("Line_No\tSequence_String\t\tStatus\t\tGC_Pct")
    print("------------------------------------------------------------")

    for line_no, dna_string in enumerate(data_stream, start=1):
        seq_len = len(dna_string)
        try:
            # Defensive check: DNA files must only contain A, T, C, G
            for base in dna_string:
                if base not in "ATCG":
                    raise ValueError(f"Corrupted nucleotide detected: '{base}'")

            # If valid, compute composition metrics
            gc_count = dna_string.count('G') + dna_string.count('C')
            gc_pct = (gc_count / seq_len) * 100 if seq_len > 0 else 0
            print(f"LN_{line_no:02d}\t{dna_string}\tPASS\t\t{gc_pct:.2f}%")

        except ValueError as data_err:
            # Catch the error, log the telemetry, keep the stream alive!
            print(f"LN_{line_no:02d}\t{dna_string}\t[FAIL]\t\t0.00% -> Skip:{data_err}")

if __name__ == "__main__":
    run_isolated_pipeline()
