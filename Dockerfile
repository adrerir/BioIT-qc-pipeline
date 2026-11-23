FROM rocker/tidyverse:4.4.1

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-pip \
    python3-venv \
    && rm -rf /var/lib/apt/lists/*

RUN Rscript -e 'if (!requireNamespace("testthat", quietly = TRUE)) install.packages("testthat", repos="https://r-project.org")'

WORKDIR /app

COPY requirements.txt .

RUN python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir --upgrade pip \
    && /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

ENV PATH="/opt/venv/bin:$PATH"

COPY src/ ./src/
COPY R/ ./R/
COPY tests/ ./tests/

ENTRYPOINT ["python3", "src/pipeline_cli.py"]
CMD ["--help"]
