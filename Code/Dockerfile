# Offline check of the whole study: unit tests, and every CSV, table and number macro rebuilt from the run archive.
# Build from the repository root. The image holds only what the analysis needs: Code/ (without runs/), Paper/generated
# and Paper/analysis (outputs and reviewer answers the scripts read and rewrite) and the evaluation checklist note;
# no report, paper or slide sources.
#   docker build -f Code/Dockerfile -t grounded-or-guessed .
#   docker run --rm grounded-or-guessed                                   # unit tests
#   docker run --rm -v "$(realpath path/to/grounded-or-guessed-runs-*.tar.gz):/runs.tar.gz:ro" grounded-or-guessed \
#     bash -c "tar xzf /runs.tar.gz && scripts/verify_regen.sh"         # rebuild from the run archive, compare byte for byte
# The image never calls an LLM: FLX_LLM_OFFLINE=1 replays answers from the cache in the run archive.
FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends poppler-utils && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir uv==0.5.11
WORKDIR /work/Code
COPY Code/requirements-lock.txt ./
RUN uv venv .venv && uv pip install --python .venv/bin/python --no-cache -r requirements-lock.txt
COPY Code /work/Code
COPY Paper/generated /work/Paper/generated
COPY Paper/analysis /work/Paper/analysis
COPY Reference/notes/evaluation-checklist.md /work/Reference/notes/evaluation-checklist.md
RUN uv pip install --python .venv/bin/python --no-cache --no-deps -e . -e third_party/semloc
ENV PATH="/work/Code/.venv/bin:$PATH" FLX_LLM_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR=/tmp/matplotlib
CMD ["pytest", "-q", "-p", "no:cacheprovider"]
