# Capstone Reproducible Analysis Skeleton

This repository contains a small, one-step reproducible analysis for my capstone project. It demonstrates how I compute basic alert quality metrics (precision and average triage time) using a small synthetic alert dataset.

## Data Note

This project uses **synthetic/mock alert data** stored in `data/alerts_sample.csv`.  
The structure (true/false positives and triage times) reflects the type of information typically found in SOC alerts, without exposing any real or sensitive institutional data.

## Reproduce This

On macOS/Linux, from the repository root, you can reproduce the analysis with one command:

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && python src/run.py

## Optional Standards Note

This analysis step and documentation practice connects to the NIST Cybersecurity Framework (CSF) 2.0 **GOVERN (GV)** Function. GOVERN defines how organizations establish and communicate their cybersecurity risk strategy and expectations.

> **“GOVERN (GV) — The organization’s cybersecurity risk management strategy, expectations, and policy are established, communicated, and monitored.”**  
> — *NIST CSF 2.0, p. 8* :contentReference[oaicite:1]{index=1}

Including this note demonstrates alignment with CSF governance expectations by documenting analysis steps, maintaining clear project structure, and ensuring reproducible execution — all practices that support traceability and communication of cybersecurity processes within a project.

