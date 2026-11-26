import os
import subprocess
import pytest

@pytest.fixture
def temp_cohort_tsv(tmp_path):
    """Creates a lightweight temporary TSV file with 20% missingness (1 of 5 rows)."""
    file_path = tmp_path / "mini_cohort.tsv"
    content = (
        "read_id\tphenotype\tchromosome\tphred_score\tindel_count\n"
        "READ_1\tResistant\tchr1\t38.5\t1\n"
        "READ_2\tSensitive\tchr2\t32.0\t0\n"
        "READ_3\tResistant\tchr10\t35.2\t2\n"
        "READ_4\tSensitive\tchr1\t29.5\t0\n"
        "READ_5\tResistant\tchr2\tNA\t3\n"
    )
    file_path.write_text(content)
    return str(file_path)

def test_pipeline_valid_execution(temp_cohort_tsv, tmp_path):
    """Test 1: Pipeline succeeds and outputs PNG when missingness is within threhold."""
    out_png = tmp_path / "test_qc.png"
    cmd = [
        "python3", "src/pipeline_cli.py",
        "--input", temp_cohort_tsv,
        "--max-missing", "25.0",
        "--output-plot", str(out_png)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)

    assert result.returncode == 0
    assert "PIPELINE COMPLETED SUCCESSFULLY" in result.stdout
    assert os.path.exists(out_png)

def test_pipeline_quality_gate_abort(temp_cohort_tsv, tmp_path):
    """Test 2: Pipeline aborts cleanly when missingness (20%) exceeds strict threshold (10%)"""
    out_png = tmp_path / "aborted_qc.png"
    cmd = [
        "python3", "src/pipeline_cli.py",
        "--input", temp_cohort_tsv,
        "--max-missing", "10.0",
        "--output-plot", str(out_png)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)

    assert result.returncode != 0
    assert "QUALITY_GATE_FAILED" in result.stdout
    assert not os.path.exists(out_png)

def test_pipeline_missing_input_file():
    """Test 3: Pipeline fails  gracefully if the input file does not exist."""
    cmd = ["python3", "src/pipeline_cli.py", "--input", "data/non_existant.tsv"]
    result = subprocess.run(cmd, capture_output=True, text=True)

    assert result.returncode == 1
    assert "CRITICAL ERROR" in result.stdout 

def test_pipeline_custom_output_path(temp_cohort_tsv, tmp_path):
    custom_png = tmp_path / "custom_report.png"
    cmd = [
        "python3", "src/pipeline_cli.py",
        "--input", temp_cohort_tsv,
        "--max-missing", "25.0",
        "--output-plot", str(custom_png)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    assert result.returncode == 0
    assert os.path.exists(custom_png) 
    assert os.path.getsize(custom_png)
