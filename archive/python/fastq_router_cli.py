import sys
import time
from Bio import SeqIO

def run_production_router(input_fastq, clean_output, fallback_output, silent=False):
    print("=== LAUNCHING CONSOLIDATED MULTI-TIER DATA ROUTER ===")
    start_time = time.time()

    try:
        # Initiliaze the zero-RAM generator pointer
        record_stream = SeqIO.parse(input_fastq, "fastq")
        print(f"[DIAGNOSTIC] Initial Stream Object RAM Footprint: {sys.getsizeof(record_stream)} bytes\n")


        print("Read_ID	\tSeq_Len\tAvg_Q\tRoute_Status")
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

            if not silent:
                print(f"{record.id}\t{seq_len}\t{avg_q:.2f}\t{status}")

        end_time = time.time()
        latency = end_time - start_time

        # Automated Markdown Report Generator
        report_path = "data/run_summary.md"
        with open(report_path, "w") as report:
            report.write("# Genomic Pipeline Run Analytics Summary\n")
            report.write(f"Generated automatically on: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            report.write("### Data Routing Statistics\n")
            report.write(f"* **Total High-Quality Yields (PASS):** {clean_count} records\n")
            report.write(f"* **Total Low-Quality Yields (FAIL):** {fallback_count} records\n\n")
            report.write("### Computational Resource Metrics\n")
            report.write(f"* **Total Pipeline Latency:** {latency:.4f} seconds\n")
            report.write(f"* **Zero-RAM Generator Boundary Size:** {sys.getsizeof(record_stream)} bytes\n\n")
            report.write("--- \n*Status: Production Data Stream Clear Cleanly Logged.*")

        print(f"\n[REPORT INSTANTIATED] Runtime metrics exported to: {report_path}")
        print("\n--- PERFORMANCES METRICS ---")
        print(f"Total High-Quality Yield Routed: {clean_count} records")
        print(f"Total Low-Quality Dumps Isolated: {fallback_count} records")
        print(f"Execution Latency Tracker: {latency:.4f} seconds")
        print(f"Post-Run Generator Footprint: {sys.getsizeof(record_stream)} bytes")
        print("[SUCCESS] Multi-tier data routing and diagnostics complete.")

    except FileNotFoundError:
        print(f"[FATAL] Storage I/O Error: Unable to locate '{input_fastq}'")
        sys.exit(1)

if __name__ == "__main__":
    # Check if the user passed the required 3 terminal paths
    if len(sys.argv) != 4:
        print("\n[USAGE ERROR] Explicit parameters required.")
        print("Syntax: python3 fastq_router_cli.py <input_fastq> <clean_output> <fallback_output>")
        sys.exit(1)

    # Check if the user appended the --silent flag onto the end of the prompt vector
    silent_mode = "--silent" in sys.argv
    # Map the Linux command line arguments straight to variable targets
    run_production_router(
        input_fastq=sys.argv[1],
        clean_output=sys.argv[2],
        fallback_output=sys.argv[3],
        silent=silent_mode
    )

