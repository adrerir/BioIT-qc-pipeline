import sys

def decode_phred_char(char):
    """Translates a single ASCII character to its numerical Phred score(Q)."""
    # Standard Sanger/Illumina ASCII-33 offset math matrix
    q_score = ord(char) - 33
    return q_score

def parse_fastq_stream(fastq_path):
    print("=== LAUNCHING HIGH-THROUGHPUT PHRED DECODER ENGINE ===")

    try:
        with open(fastq_path, "r") as f:
            while True:
                # Extract the strcit 4-line FASTQ block unit natively
                l1 = f.readline().strip()
                if not l1: break # End of file stream reached

                l2 = f.readline().strip()
                l3 = f.readline().strip()
                l4 = f.readline().strip() # Quality score row

                read_id = l1.split()[0]

                print(f"\n[TARGET]: {read_id}")
                print(f"Base_Position\tASCII_Char\tPhread_Q_Score\tAccuracy_Rating")
                print("-----------------------------------------------------------------------")

                total_q = 0
                for pos, char in enumerate(l4, start=1):
                    q = decode_phred_char(char)
                    total_q += q

                    # Map numerical metric ranges to functional engineering statuses
                    if q >= 30:
                        rating = "Benchmark Production (99.9% Accuracy)"
                    elif q >= 20:
                        rating = "Acceptable Standard (99.0% Accuracy)"
                    elif q >= 0:
                        rating = "Garbage / Dead Base (100% Error Risk)"
                    else:
                        rating = "High Error Risk Zone"

                    print(f"POS_{pos:02d}\t\t{char}\t\t{q}\t\t{rating}")

                avg_q = total_q / len(l4) if l4 else 0
                print(avg_q, total_q)
                print(f"--> Cumulative Read Processing Metrics: Average Q-Score = {avg_q:.2f}")

        print("\n[SUCCESS] Continuous stream parsing and Phred conversions complete.")

    except FileNotFoundError:
        print(f"[FATAL] System I/O Error: Missing dataset file at '{fastq_path}'")
        sys.exit(1)

if __name__ == "__main__":
    target_fastq = "data/sample_reads.fastq"
    parse_fastq_stream(target_fastq)




