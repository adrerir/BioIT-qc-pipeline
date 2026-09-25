# BioHPC-DataOps-Core
### High-Throughput Linux Genomic Pipeline & Resource Constrained Data Ops

Developed by **Adri** | Final-Year Biotechnology Student transitioning to Genomics HPC & Cloud Bio-IT Data Engineering.

---

## Core System Architecture
This production-ready workspace demonstrates robust data engineering mechanics to handle high-throughput genomic data layers under strict compute environments. The framework was developed on a **Lenovo Ideapad L3 (Intel i5, 4 Cores/8 Threads, 8BG RAM)** running **Ubuntu Linux via WSL2**, entirely managed under ** keyboard-driven terminal workflows**.

### Key Technical Achievements
* **Resource Safety Capping:** Implemented kernel-level virtual memory governance via 'ulimit -v 2097152 (2GB), preventing runaway sequencing loops from triggering OS out-of-memory faults.
* **Low-Priority Process Scheduling:** Throttled high-throughput data parsing loads using 'nice -n 19' computation scheduling to ensure host hardware stability.
* **Stream-Aware Text Processing:** Deployed zero-RAM bufferingfilters via 'grep', 'grep -v' and tab-delimited 'awk' regex combinationsto process streaming sequences without caching data to active memory blocks.
* **Dual-Stream Isolation Boundaries:** Structured automatic log partitioning by separating clean variant datasets ('>') from pipeline error telemetry channels('2') 

---

## Repository Blueprint
* '/scripts/mega_pipeline.sh': The core executable processing framework driving automated quality filters.
* '/config/wsl_hpc_profile': Hardened configuration profile documenting active environment variables and memeory ceilings.
* '.gitignore': Automated data compliance engine blocking raw sequence file exposure ('*.fastq', '*.vcf').

---

## Deployment & Verification Quick-Start
To verify the resource safety boundaries locally, execute the memory limit loop check:
'''bash
awk 'BEGIN { while(1) a[i++] = "GENOMICS_DATA_STREAM" }'
'''

*Expected Terminal Telemetry:* 'Cannot alocate memory' or 'Killed' within seconds. proving active resource governance.
