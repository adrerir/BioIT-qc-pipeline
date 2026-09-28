import sys
import time

def monitor_list_bloat():
    print(f"=== STARTING PYTHON RAM DIAGNOSTIC ===")
    print(f"WSL2 Memory Ceiling Constraint: Active")

    # 1. Initialise an empty list buffer
    genomic_records = []

    # 2. Track inital empty overhead
    initial_bytes = sys.getsizeof(genomic_records)
    print(f"Initial empty list size: {initial_bytes} bytes\n")
    print(f"Records\t\tList RAM Allocated (Bytes)\tGrowth Spike")
    print(f"-------------------------------------------------------------")

    last_size = initial_bytes 

    # 3. Simulate streaming 100,000 genomics strings into the array 
    for i in range(1, 100001):
        # Create a mock sequencing read identifier string
        mock_read = f"@SEQ_ID_{i:06d}_ILLUMINA_FLOWCELL_TILE_BLOCK"
        genomic_records.append(mock_read)

        # Query cureent memory fingerprints
        current_size = sys.getsizeof(genomic_records)

        # Log metrics everytime Python is forced to scale its memory box 
        if current_size != last_size:
            spike = current_size - last_size
            print(f"{i}\t\t\t{current_size}\t\t\t+{spike} bytes")
            last_size = current_size

if __name__ == "__main__":
   monitor_list_bloat()
EOF


