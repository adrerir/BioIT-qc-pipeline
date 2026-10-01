import time
import sys

def stream_genomic_file(file_path):
    """Safely opens a file path and yields cleaned line one-by-one."""
    try:
        with open(file_path, "r") as f:
            for line in f:
                cleaned = line.strip().upper()
                if not cleaned:
                    continue # Skip structural blank space defensively
                yield cleaned
    except FileNotFoundError:
        print(f"\n[FATAL ERROR] Sytem I/O error: The requested target files was not found at: {file_path}")
        sys.exit(1)

def execute_production_stream(target_file):
    print("\n=== MODE 2: LAUNCHING PRODUCTION STREAM PARSER ===")

    # Initialize pointer
    data_stream = stream_genomic_file(target_file)
    print(f"[INFO] Initial Generator Stream Object Footprint: {sys.getsizeof(data_stream)} bytes")

    print("Line_No\tSequence_String\t\tStatus\t\tGC_Ratio")
    print("------------------------------------------------------------")

    for line_no, dna_string in enumerate(data_stream, start=1):
        try:
            # Defensive check: DNA files must only contain A, T, C, G
            for base in dna_string:
                if base not in "ATCG":
                    raise ValueError(f"Corrupted nucleotide detected: '{base}'")

            # If valid, compute composition metrics
            gc_count = dna_string.count('G') + dna_string.count('C')
            gc_pct = (gc_count / len(dna_string)) * 100 
            print(f"LN_{line_no:02d}\t{dna_string}\t[PASS]\t\t{gc_pct:.2f}%")

        except ValueError as data_err:
            # Catch the error, log the telemetry, keep the stream alive!
            print(f"LN_{line_no:02d}\t{dna_string}\t[FAIL]\t\t0.00% -> Skip:{data_err}")

def run_master_capsule():
    print("==========================================================")
    print("           BIOHPC DATA-OPS MASTER ENGINE: WEEK 1          ")
    print("==========================================================")

    # Default pipeline sample file path
    sample_datasets = "/tmp/live_sequences.txt"

    # Mode 1: Quick Structural Memory Check
    print("=== MODE 1: LIST REALLOCATION OVERHEAD OVERVIEW ===")
    mock_array = []
    initial_ram = sys.getsizeof(mock_array)
    print(f"Empty dynamic memory array base size: {initial_ram} bytes")

    start_bench = time.time()
    for i in range(1, 10001):
        mock_array.append(f"@MOCK_READ_{i}")
    end_bench = time.time()

    final_ram = sys.getsizeof(mock_array)
    print(f"Array memory bloat after 10,000 strings: {final_ram} bytes")
    print(f"Allocation calculation latency: {end_bench - start_bench:.4f} seconds")

    # Mode 2: Launch the production stream pipeline
    execute_production_stream(sample_datasets)
    print("\n[SUCCESS] Master Core Week 1 Integration run completely cleanly.")

if __name__ == "__main__":
    run_master_capsule()
