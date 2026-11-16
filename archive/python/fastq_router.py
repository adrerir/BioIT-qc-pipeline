import sys
import time
from Bio import SeqIO

def run_production_router(input_fastq, clean_output, fallback_output):
    print("=== LAUNCHING CONSOLIDATED MULTI-TIER DATA ROUTER ===")
    start_time = time.time()

    try:
        # Initiliaze the zero-RAM generator pointer
        record_stream = SeqIO.parse(input_fastq, "fastq")
        print(f"[DIAGNOSTIC] Initial Stream Object RAM Footprint: {sys.getsizeof(record_stream)} bytes\n")


        print("Read_ID\tSeq_Len\tAvg_Q\tRoute_Status")
        print("----------------------------------------------------------------")


        # Open both destination output channels simultaneously in safe write mode
        with open(clean_output, "w") as clean_file, open(fallback_output,"w") as fallback_file:

            clean_count = 0
            fallback_count = 0

            for record in record_stream:
                # Intercept the numerical array natively from letter_annotations
                quality_scores = record.letter_annotations["phred_quality"]
                seq_len = len(quality_scores)

                # Compute the mathematical average quality score on-the-fly
                avg_q = sum(quality_scores) / seq_len if seq_len > 0 else 0

                # The dynamic quality gate router
                if avg_q >= 30.0:
                    # Pass: Route high-quality read to the production yield file
                    SeqIO.write(record, clean_file, "fastq")
                    clean_count += 1
                    status = "PASS (Clean)"

                else:
                    # Fail: Route garbage/low-quality read to the fallback dumpster file
                    SeqIO.write(record, fallback_file, "fastq")
                    fallback_count += 1
                    status = "FAIL (Fallback)"

                print(f"{record.id}\t{seq_len}\t{avg_q:.2f}\t{status}")

        end_time = time.time()
        print("\n--- PERFORMANCES METRICS ---")
        print(f"Total High-Quality Yield Routed: {clean_count} records")
        print(f"Total Low-Quality Dumps Isolated: {fallback_count} records")
        print(f"Execution Latency Tracker: {end_time - start_time:.4f} seconds")
        print(f"Post-Run Generator Footprint: {sys.getsizeof(record_stream)} bytes")
        print("[SUCCESS] Multi-tier data routing and diagnostics complete.")

    except FileNotFoundError:
        print(f"[FATAL] Storage I/O Error: Unable to locate '{input_fastq}'")
        sys.exit(1)

if __name__ == "__main__":
    run_production_router(
        input_fastq = "data/sample_reads.fastq",
        clean_output = "data/clean_yield.fastq",
        fallback_output = "data/fallback_yield.fastq"
    ) 
