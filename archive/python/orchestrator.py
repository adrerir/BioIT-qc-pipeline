import sys
import argparse
import subprocess
import os

def main():
    # 1. Industrial CLI Argument Vectoring via argparse
    parser = argparse.ArgumentParser(
        description="Stream-route genomic allignments directly into downstream r analytical engines."
    )
    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Path to the raw input mock_allugnment.tsv file."
    )
    parser.add_argument(
        "--min-burden", "-b",
        type=int,
        default=10,
        help="Minimum mutation indel burden threshold for R filtering."
    )

    args = parser.parse_args()

    # 2. System Level Guar Rails
    if not os.path.exists("R/high_throughput_cigar_parser.R"):
        print(f"CRITICAL SYSTEM ERROR: Downstream R engine [R/high_throughput_cigar_parser.R] missing.")
        sys.exit(1)

    print(f"=== ORCHESTRATION LAYER LAUNCHED ===")
    print(f"Streaming Target: {args.input} -> R/high_throughput_cigar_parser.R (Threshold: >={args.min_burden})")

    # 3. Memory-Safe Low-Level Interprocess Pipe Construction
    # We use Popen to open a non-blocking asynchronous data line.
    # Instead of reading the file into RAM, we pass its file descriptor directly to stdout
    try:
        with open(args.input, "r") as file_stream:
            # Launch the R analysis script as background process accepting standdard input (stdin)
            r_process = subprocess.Popen(
                ["Rscript", "R/high_throughput_cigar_parser.R", "-", str(args.min_burden)],
                stdin=file_stream,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            # Capture the output from R as it finishes processing
            stdout_output, stderr_output = r_process.communicate()

            # Check for downstream engine failures
            if r_process.returncode != 0:
                print("\n CRITICAL EXCEPTION IN DOWNSTREAM R ENGINE:")
                print(stderr_output)
                sys.exit(r_process.returncode)

            # 4. Production Reporting Output Handshake
            print(stdout_output)

    except Exception as e:
        print(f"ORCHESTRATION EXCEPTION TRIGGERED: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()












