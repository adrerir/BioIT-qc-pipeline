import sys
from Bio import SeqIO

def run_biopython_pipeline(fasta_path):
    print("=== LAUNCHING INDUSTRIAL BIOPYTHON STREAM PARSER ===")

    try:
        # SeqIO.parse initializes an automated generated stream pointer
        record_stream = SeqIO.parse(fasta_path, "fasta")
        print(f"[INFO] Biopythin stream generator initialized at {sys.getsizeof(record_stream)} bytes.")

        print("\nRecord_ID\tDescription\t\tSeq_Len\tFirst_10_Bases")
        print("-----------------------------------------------------------------------")

        for record in record_stream:
            #Extract attributes natively from the Biopython object layout
            rec_id = record.id
            desc = record.description.replace(rec_id, "").strip()
            seq_str = str(record.seq).upper()
            seq_len = len(seq_str)
            snippet = seq_str[:10]

            print(f"{rec_id}\t{desc[:20]}\t\t{seq_len}\t{snippet}...")

        print("\n[SUCCESS] Industrial Biopython record parsing complete.")

    except FileNotFoundError:
        print(f"[FATAL] Storage I/O Error: Unable to locate file at '{fasta_path}'")
        sys.exit(1)

if __name__ == "__main__":
    target_data = "data/target_sequences.fasta"
    run_biopython_pipeline(target_data)

