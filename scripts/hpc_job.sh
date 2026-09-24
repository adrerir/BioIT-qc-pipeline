#!/bin/bash
echo " Starting high-throughput genomic data validation filter..."
nice -n 19 grep -v "^#" mock_variants.vcf | awk '$6 >= 70 {print "VALID_VARIANT:", $1, $2, "QUAL="$6}' > clean_variants.log 2> pipeline_crash.err
echo " Pipeline execution finsihed safely."
