# ChordLens Harmonic Progression Analyzer

## ChordLens

Predicts harmonic tension and release in symbolic chord progressions and explains why a transition feels stable or unresolved.

```mermaid
flowchart LR
A[Music representation] --> M[ML or analytical engine] --> R[Explainable music output]
```

## Run

```bash
python -m pip install -r requirements.txt
python run.py
```

Creates `artifacts/harmony_report.json`. Included data is synthetic or text-only. Use only audio and lyrics for which you have permission. This is an educational music-technology prototype, not medical, psychological, copyright, or professional mastering advice.

## License

MIT
