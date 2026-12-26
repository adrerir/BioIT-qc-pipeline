#!/usr/bin/env nextflow
nextflow.enable.dsl=2

// 1. Default Pipeline Parameters (Overridable from the CLI via --input, --max_missing)
params.input       = "${projectDir}/data/capstone_cohort.tsv"
params.max_missing = 10.0
params.outdir      = "${projectDir}/results/nextflow_out"

// 2. Process 1: Execute R Clinical QC & Plotting Engine
process RUN_CLINICAL_QC {
    tag "${cohort_file.baseName}"
    publishDir "${params.outdir}", mode: 'copy'

    input: 
    path cohort_file
    val max_missing_pct
    path r_script

    output:
    path "${cohort_file.baseName}_qc.png", emit: qc_plot
    path "${cohort_file.baseName}_summary.txt", emit: qc_log

    script:
    """
    Rscript ${r_script} ${max_missing_pct} ${cohort_file.baseName}_qc.png < ${cohort_file} > ${cohort_file.baseName}_summary.txt
    """
}

// 3. Process 2: Downstream Audit Rececipt Logger
process LOG_COMPLETION {
    tag "${summary_txt.baseName}"   
    publishDir "${params.outdir}", mode: 'copy'

    input:
    path summary_txt

    output:
    path "${summary_txt.baseName}_audit.txt"

    script:
    """
    echo "=== NEXTFLOW AUDIT RECEIPT ===" > ${summary_txt.baseName}_audit.txt
    echo "Timestamp: \$(date)" >> ${summary_txt.baseName}_audit.txt
    echo "Validated Summary File: ${summary_txt}" >> ${summary_txt.baseName}_audit.txt
    grep "Ingested" ${summary_txt} >> ${summary_txt.baseName}_audit.txt
    """
}

// 4. Workflow Block: Connects Input Channels -> Process 1 -> Process 2
workflow {
    input_ch   = Channel.fromPath(params.input, checkIfExists: true)
    script_ch = Channel.value(file("${projectDir}/R/clinical_qc_engine.R", checkIfExists: true))

    RUN_CLINICAL_QC(input_ch, params.max_missing, script_ch)
    LOG_COMPLETION(RUN_CLINICAL_QC.out.qc_log)
}
