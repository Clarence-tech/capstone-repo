# Capstone Reproducible Analysis Skeleton

Short, one-step analysis for my capstone study: compute basic alert quality metrics (precision and average triage time) from a small synthetic security alert dataset.

## Data Note

This project uses **synthetic/mock alert data** in `data/alerts_sample.csv`.  
The structure (true/false positives and triage times) approximates real SOC alerts without exposing any sensitive or institutional data.

## Reproduce this

On macOS/Linux, from the repository root, run:

```bash
python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && python src/run.py

