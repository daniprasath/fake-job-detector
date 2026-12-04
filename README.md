# Fake Job Detector

AI + cybersecurity tool that checks whether a job posting is a scam.

**Live demo:** https://fake-job-detector-70xa.onrender.com

## Features
- ML model (TF-IDF + Logistic Regression) trained on the EMSCAD dataset
- Scam phrase detection (registration fee, no interview, etc.)
- HR email check (free email domains)
- Apply-link check (no HTTPS, IP URL, suspicious domain/TLD)
- Combined risk score (0-100%) with reasons

## Results
- Accuracy: 98%
- Fake-class recall: ~90%, precision: ~76%

## Tech Stack
Python, Flask, scikit-learn, pandas, Gunicorn, Render

## Disclaimer
This tool gives an estimate only. Always verify the company on its official website. Never pay money for a job.
