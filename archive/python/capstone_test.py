import sys
from Bio import SeqIO

def production(input, silent=False):
    print("WEEK 2 CAPSTONE: INDEPENDENT STREAM METRICS")
    line_amount = 0
    
    try:
        # Initialize the generator
        stream = SeqIO.parse(input, "fastq")
        print(f"Target file: {input}\n")

        for line in stream:
            quality_scores = line.letter_annotations["phred_quality"]
            line_amount += 1
            
            if not silent:
                print(f"{line.id}\tQUALITY MATRIX:\t{quality_scores}")
    
        print(f"\n[SUCCESS] {line_amount} records mapped to numerical structures with zero RAM bloat")

    except FileNotFoundError:
        print(f"[FATAL] File not found: Unable to locate '{input}'")
        sys.exit(1)

if __name__ == "__main__":
    # Check the amount of terminal path
    if len(sys.argv) != 2:
        print("\n Parameter error!")
        sys.exit(1)

    silent_mode = "--silent" in sys.argv

    production(
        input=sys.argv[1],
        silent=silent_mode
    )      
