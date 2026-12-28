# Tableau de Bord Entonnoir de Recrutement

Synthetic-data learning project built in December 2026 to practise the skills in the Zefir Talent Acquisition Intern job description. It uses invented demo records only, not real company or user data.

## What it does
- Modele l entonnoir candidature, screening, entretien et offre avec conversions et delais par etape.
- Detecte les etapes ou les candidats attendent trop longtemps et ou les abandons augmentent.
- Segmente par poste, source et recruteur pour separer problemes de volume et problemes de qualite.
- Publie des indicateurs quotidiens avec definitions stables, reserves et alertes sur les derivees.

## Architecture
```mermaid
flowchart LR
  A[Synthetic records] --> B[Validation and scoring]
  B --> C[Ranking and flagging]
  C --> D[Report with monitoring guardrails]
  D --> E[Human review before action]
```

## Run
```bash
python3 main.py
python3 test_main.py
```

## Metrics and monitoring
- Mean score and flagged share tracked per run; drift check compares weekly means.
- Guardrail: flagged cases need human review; scores never trigger action alone.
- Limitations: synthetic data, simple weights, no production integration yet.
