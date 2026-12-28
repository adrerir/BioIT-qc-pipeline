# BioHPC-DataOps-Core
### Containerized Genomic QC Pipeline (Python + R + Docker Nextflow)

Developed by **Adri** | Final-Year Biotechnology Student transitioning to Genomics Data Engineering & Cloud Bio-IT.

A reproducible, multi-sample genomic quality-control pipeline engineered under strict compute constraints (8 GB RAM laptop / WSL2 Ubuntu) and designed to scale cleanly to cloud execution.

---

## Architecture

```mermaid
flowchart LR
	A["Input TSV Cohorts<br/>(data/samples/*tsv)"] --> B["Nextflow DSL2<br/>(main.nf)"]
	C["R QC ENgine<br/>(Value Channel)"] --> B
	B --> D["RUN_CLINICAL_QC<br/>(Docker: bioit-qc-pipeline:v1)"]
	D --> E["QC Plots (*_qc.png)<br/>& Summary ((*_summary.txt)"]
	D --> F["LOG_COMPLETION<br/>(Unique *_audit.txt)"]
	E --> G["results/nextflow_out/"]
	F --> G
```

## Key Engineering Features
- **Modular Multi-Languange Design:** Memory-safe Python CLI (`src/pipeline_cli.py`), R `tidyverse`/`ggplot2` QC & headless plotting engine (`R/clinical_qc_engine.R`), automated test suites (`tests/` via `pytest` + `testthat`), and legacy Phase 1 & 2 scripts preserved under `archive/`.
- **Containerized Reproducibility:** Multi-language Docker image `bio-qc-pipeline:v1` (`rocker/tidyverse:4.4.1` + Python 310 venv) enforcing non-root UID/GID file ownership (`-u $(id -u):$(id -g)`) and a `2 GB` container memory cap.
- **Multi-Sample Nextflow DSL2 Orchestration:**
  - `Channel.fromPath` for cohorts inputs and `Channel.value` for the reusable R script (prevents queue channel exhaustion across multiple samples).
  - Per-sample tagged execution and unique `*_audit.txt` receipts (prevents `publishDir` filename collisions).
  - Verified `-resume` task caching and fail-fast chaos testing against malformed/missing-data inputs.
- **Data & Repository Hygiene:** `gitignore` blocks raw sequencing files (`*.fastq.gz`, `*.bam`, `*.vcf.gz`), Nextflow caches (`work/`, `.nextflow/`), Python caches (`__pycache__/`, `.pytest_cache/`), and `.env` secrets.

## Verified Benchmarks
Benchmarked locally on WSL2 Ubuntu (Lenovo Ideapad L3, 8 GB physical RAM ceiling):

| Metric | Verified Result |
|---|---|
| Dataset Size | 100,00 variant records (`data/stress_100k.tsv`) |
| Execution Time | **2.66 seconds** |
| Peak Client RAM | **~52.2 MB** |
| Container Memory Cap | `2 GB` (`docker-compose.yml` & `nextflow.config`) |

## Quickstart

## Prerequisites
- Docker Engine (`docker.io`)
- Nextflow (`26.10.7`)

### 1. Run Multi-Sample Nextflow Pipeline
```bash
nextflow run main.nf --input "data/samples/*.tsv"
```

### 2. Re-run with Task Caching (`-resume`)
```bash
nextflow run main.nf --input "data/samples/*.tsv" -resume
```
*(Set `cleanup = false` in `nextflow.config` when retaining `work/` artifacts for `-resume`.)*

### 3. Override Missing-Data Quality Gate
```bash
nextflow run main.nf --input "data/samples/*.tsv" --max_missing 5.0
```

### 4. Standalone Docker Compose Run
```bash
docker compose up --build
```

### 5. Run Automated Tests
```bash
pytest
Rscript -e "testthat::test_dir('tests')"
```

## Engineering Challenges & Architecture Evolution
- **From `ulimit -v` to Container Memory Governance:** Phase 1 originally enforced a 2 GB *virtual* memory cap (`ulimit -v 2097152`) for Bash streaming scripts. When migrating to Nextflow (JVM), Java's virtual address-space reservations triggered `AllocateHeap` failures despite **1.59 GB phyical RAM and 1 GB swap remaining free** (confirmed via `hs_err-pid*.log`). Removed `ulimit -v` from `~/.bashrc` and moved memory enforcement to physical/container boundaries (`docker --memory=2g` + `NXF_OPTS` `Xmx512m`).
- **Docker `ENTRYPOINT` vs. Nextflow:** Overrode the image's hardcoded `ENTRYPOINT` ["python3", "src/pipeline_cli.py"]' cleanly at runtime with `--entrypoint ""` inside `docker.runOptions` so Nextflow's Bash wrapper executes without collision (using `CMD` instead of `ENTRYPOINT` is noted for future rebuilds).
- **Queue vs. Value Channels:** Switched the shared R QC script from `Channel.fromPath` (single-use queue) to `Channel.value(file(...))` so every cohort sample runs cleanly without starving subsequent samples.

## Roadmap
- [x] Phase 1-2: Linux CLI, memory-safe Python streaming, R `tidyverse` QC & headless plotting
- [x] Phase 3. Week 1: Modular refractor, `pytest`/`testthat` tests, Dockerization, 100k benchmark
- [x] Phase 3, Week 2: Containerized Nextflow DSL2, multi-sample channels, `-resume`, chaos testing
- [ ] Phase 4: Cloud deployment & scaling on **AWS (EC2, S3, IAM)**

