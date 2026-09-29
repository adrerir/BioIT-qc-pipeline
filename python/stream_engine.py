import sys
def genomic_stream_generator():
    for i in range(1, 100001):
        yield f"@SEQ_ID_{i:06d}_ILLUMINA_FLOWCELL_TILE_BLOCK"

if __name__ == "__main__":
    stream = genomic_stream_generator()
    print("=== STARTING GENERATOR STREAM DIAGNOSTIC ===")
    print(f"Initial stream object RAM size: {sys.getsizeof(stream)} bytes")
    print("Processing first 5 stream evaluations line-by-line:")
    for _ in range(5):
        print(next(stream))
    print(f"Final stream object RAM size after partial consumption: {sys.getsizeof(stream)} bytes")

