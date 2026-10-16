import sys
from Bio import SeqIO

def hybrid_production(input_data, silent=False):

    try:
        record_stream = SeqIO.parse(input_data, "fastq")

        report_path = "data/quality_matrix.tsv"
        with open(report_path, "w") as report:
            report.write("read_id\tbase_position\tphred_score\n")

            for record in record_stream:
                quality_scores = record.letter_annotations["phred_quality"]

                for index, score in enumerate(quality_scores, start=1):
                    report.write(f"{record.id}\t{index}\t\t\t{score}\n")

    except FileNotFoundError:
        print(f"[FATAL]: Input file not found in '{input_data}'")
        sys.exit(1)

if __name__ == "__main__":

    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("\n[PERIMETER ERROR]")
        sys.exit(1)

    silent_mode = "--silent" in sys.argv

    hybrid_production(
        input_data=sys.argv[1],
        silent=silent_mode
    )
