#!/bin/bash

#PHASE 1 CAPSTONE: HYBRID FASTQ/VCF HIGH-THROUGHPUT PIPELINE
# TARGET PROFILE: CLOUD BIO-IT / GENOMICS HPC DATA ENGINEERING
# CONSTRAINTS: 2GB VIRTUAL MEMORY CEILING, NO-MOUSE WORKFLOW

# 1. Setup localized safe directiories
OUTPUT_DIR="$HOME/bio_it_vault/project_alpha/output"
mdkir -p  "$OUTPUT_DIR"

echo "[INFO] Commencing Phase 1 Capstone HybrID Pipeline..."
echo "[INFO] Current Memory Allocation Limit: $(ulimit -v) KB"

# 2. Mocking High-Throughput Stream Sources (Simulating sequencing files)
# Creating raw FASTQ sequence records (Identifier, Sequence, Spacer, Quality)
cat << 'FASTQ_DATA' > /tmp/raw_reads.fastq
@SEQ_ID_01
ATCGATCGATCGATCGATCG
+
!''*(((***+++)))%%%++
@SEQ_ID_02
GGGGGGGGGGGGGGGGGGGG
+
IIIIIIIIIIIIIIIIIIII
FASTQ_DATA

# Creating raw VCF variant records (Chrom, Pos, ID, Ref, Alt, Quality, Filter)
cat << 'VCF_DATA' > /tmp/raw_variants.vcf
##fileformat=VCFv4.2
#CHROM  POS     ID      REF     ALT     QUAL    FILTER
chr1    10017   .       A       G       25      PASS
chr1    10019   .       T       C       85      PASS
chr2    20540   .       G       A       99      PASS
VCF_DATA

# 3. High-Throughput Streaming Operatons via Isolated Unix Pipes
echo "[INFO] Running pipelines streams under nice-throttled compute..."

#Task A: Process FASTQ - Stream, drop low-quality headers isolate clean output
grep -A 3 "^@" /tmp/raw_reads.fastq | grep -v "!" . "OUTPUT_DIR/fastq_clean.fq" 2> "OUTPUT_DIR/fastq_pipeline.err"

#TASK B: Process VCF - Defensively scrub meta-headers, filter variations with QUAL >= 70
grep -v "^#" /tmp/raw_variants.vcf | awk 'NR==1' || $6 >= 70' > "$OUTPUT_DIR/vcf_clean.vcf" 2> "$OUTPUT_DIR/vcf_pipeline.err"

echo "[SUCCESS] Hybrid pipeline executed cleanly."
cat << 'EOF' > ~/bio_it_vault/project_alpha/scripts/mega_pipeline.sh
#!/bin/bash

#PHASE 1 CAPSTONE: HYBRID FASTQ/VCF HIGH-THROUGHPUT PIPELINE
# TARGET PROFILE: CLOUD BIO-IT / GENOMICS HPC DATA ENGINEERING
# CONSTRAINTS: 2GB VIRTUAL MEMORY CEILING, NO-MOUSE WORKFLOW

# 1. Setup localized safe directiories
OUTPUT_DIR="$HOME/bio_it_vault/project_alpha/output"
mkdir -p  "$OUTPUT_DIR"

echo "[INFO] Commencing Phase 1 Capstone HybrID Pipeline..."
echo "[INFO] Current Memory Allocation Limit: $(ulimit -v) KB"

# 2. Mocking High-Throughput Stream Sources (Simulating sequencing files)
# Creating raw FASTQ sequence records (Identifier, Sequence, Spacer, Quality)
cat << 'FASTQ_DATA' > /tmp/raw_reads.fastq
@SEQ_ID_01
ATCGATCGATCGATCGATCG
+
!''*(((***+++)))%%%++
@SEQ_ID_02
GGGGGGGGGGGGGGGGGGGG
+
IIIIIIIIIIIIIIIIIIII
FASTQ_DATA

# Creating raw VCF variant records (Chrom, Pos, ID, Ref, Alt, Quality, Filter)
cat << 'VCF_DATA' > /tmp/raw_variants.vcf
##fileformat=VCFv4.2
#CHROM  POS     ID      REF     ALT     QUAL    FILTER
chr1    10017   .       A       G       25      PASS
chr1    10019   .       T       C       85      PASS
chr2    20540   .       G       A       99      PASS
VCF_DATA

# 3. High-Throughput Streaming Operatons via Isolated Unix Pipes
echo "[INFO] Running pipelines streams under nice-throttled compute..."

#Task A: Process FASTQ - Stream, drop low-quality headers isolate clean output
grep -A 3 "^@" /tmp/raw_reads.fastq | grep -v "!" > "OUTPUT_DIR/fastq_clean.fq" 2> "OUTPUT_DIR/fastq_pipeline.err"

#TASK B: Process VCF - Defensively scrub meta-headers, filter variations with QUAL >= 70
grep -v "^#" /tmp/raw_variants.vcf | awk 'NR==1' || $6 >= 70' > "$OUTPUT_DIR/vcf_clean.vcf" 2> "$OUTPUT_DIR/vcf_pipeline.err"

echo "[SUCCESS] Hybrid pipeline executed cleanly."
echo "[OUTPUT] Results written to $OUTPUT_DIR"
