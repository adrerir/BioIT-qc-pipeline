import sys
from Bio import SeqIO

def stream_fastq_metrics(fastq_path):
    print("=== LAUNCHING INDUSTRIAL BIOPYTHON FASTQ PIPELINE ===")

    try:
        # SeqIO.parse initiliazes an automated zero-RAM stream pointer
        record_stream = SeqIO.parse(fastq_path, "fastq")
        print(f"[INFO] Initial Generator Stream Footprint: {sys.getsizeof(record_stream)} bytes\n")

        print("Read_ID\t\tSeq_Length\tAvg_Q_Score\tFirst_5_Numerical_Phred_Scores")
        print("---------------------------------------------------------------------------------------")

        for record in record_stream:
            # Extract basic identifiers natively
            read_id = record.id
            seq_len = len(record.seq)

            # Pull the pre-calculated numerical array directly from letter_annotations
            quality_scores = record.letter_annotations["phred_quality"]

            # Calculate metrics dynamically on-the-fly
            avg_q = sum(quality_scores) / seq_len if seq_len > 0 else 0
            snippet = quality_scores[:5]

            print(f"{read_id}\t\t{seq_len}\t\t{avg_q:.2f}\t\t{snippet}")

        print("\n[SUCCESS] Biopython high-throughput record processing complete.")

    except FileNotFoundError:
        print(f"[FATAL] Storage I/O Error: Unable to locate file at '{fastq_path}'")
        sys.exit(1)

if __name__ == "__main__":
    target_fastq = "data/sample_reads.fastq"
    stream_fastq_metrics(target_fastq)

