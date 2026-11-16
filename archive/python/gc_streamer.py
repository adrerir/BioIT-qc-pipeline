import sys

def simulate_genomic_reads():
    """Simulates a stream  of raw high-throughput DNA sequences."""
    reads = [
        "ATCGATCGATCGATCGATCG",
        "GGGGGGGGGGGGGGGGGGGG",
        "ATATATATATATATATATAT",
        "CCCCCCCGGGGGGGTTTTTT",
        "AAAAAAAATTTTTTTTGGGG"
    ] 
    for read in reads:
        yield read

def calculate_gc_metrics():
    print("===STARTING HIGH-THROUGHPUT GC-STREAM PIPELINE ===")

    # Instantiate the lightweight stream pointer 
    read_stream = simulate_genomic_reads()
    print(f"Initial streaming engine RAM footprint: {sys.getsizeof(read_stream)} bytes\n")

    print("Read_ID\tSequence_Length\tGC_Count\tGC_Percentage")
    print("-------------------------------------------------------------")

    # Process the stream element-by-element with near zero memory allocation
    for index, dna_sequence in enumerate(read_stream, start=1):
        dna_sequence = dna_sequence.strip().upper()
        seq_len = len(dna_sequence)

        # Calculate composition completely on-the-fly
        g_count = dna_sequence.count('G')
        c_count = dna_sequence.count('C')
        gc_total = g_count + c_count
        gc_pct = (gc_total / seq_len) * 100 if seq_len > 0 else 0

        print(f"READ_{index:02d}\t{seq_len}\t\t{gc_total}\t\t{gc_pct:.2f}%")

if __name__ == "__main__":
    calculate_gc_metrics()
