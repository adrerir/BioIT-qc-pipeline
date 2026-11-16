import os
import sys
import time
import argparse
import subprocess

def main():
    parser = argparse.ArgumentParser(
        description="End-to-End Genomic QC Stream & Diagnostic Reporting Pipeline"
    )
    parser.add_argument("-i", "--input", required=True, help="Input cohort TSV path")
    parser.add_argument("-m", "--max-missing", type=float, default=15.0, help="Max allowed NA percentage (default: 15.0)")
    parser.add_argument("-o", "--output-plot", default="results/capstone_qc_report.png", help="Output PNG path")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"CRITICAL ERROR: Input file [{args.input}] does not exist.")
        sys.exit(1)

    r_engine = "R/clinical_qc_engine.R"
    if not os.path.exists(r_engine):
        print(f"CRITICAL ERROR: R engine [{r_engine}] missing.")
        sys.exit(1)

    print("===========================================================")
    print("   LAUNCHING PHASE 2 PRODUCTION BIO-IT CAPSTONE PIPELINE   ")
    print("===========================================================")
    start_time = time.time()


    try:
        with open(args.input, "r") as stream_handle:
            process = subprocess.Popen(
                ["Rscript", r_engine, str(args.max_missing), args.output_plot],
                stdin=stream_handle,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            stdout, stderr = process.communicate()

            if process.returncode != 0:
                print("\n[PIPELINE ABORTED] Downstream R Quality Triggered:")
                print(stderr.strip())
                sys.exit(process.returncode)

            print(stdout.strip())

    except Exception as e:
        print(f"SYSTEM EXCEPTION: {str(e)}")
        sys.exit(1)

    elapsed = time.time() - start_time
    print("===============================================================")
    print(f"   PIPELINE COMPLETED SUCCESSFULLY IN {elapsed:.3f} SECONDS   ")
    print("===============================================================")

if __name__ == "__main__":
    main() 
