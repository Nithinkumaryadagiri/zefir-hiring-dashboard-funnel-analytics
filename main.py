"""Synthetic learning demo for Tableau de Bord Entonnoir de Recrutement. Stdlib only."""
import json, math

RECORDS = [{'name': 'case_1', 'quality': 0.55, 'impact': 0.9, 'risk': 0.2}, {'name': 'case_2', 'quality': 0.64, 'impact': 0.83, 'risk': 0.31}, {'name': 'case_3', 'quality': 0.73, 'impact': 0.76, 'risk': 0.42}, {'name': 'case_4', 'quality': 0.82, 'impact': 0.69, 'risk': 0.53}, {'name': 'case_5', 'quality': 0.91, 'impact': 0.62, 'risk': 0.64}]

def score(record):
    return round(sum(record[k] * w for k, w in WEIGHTS.items()), 3)

WEIGHTS = {'quality': 0.6, 'impact': 0.4}

def analyse(records=RECORDS):
    scored = sorted(({**r, "score": score(r)} for r in records), key=lambda r: r["score"], reverse=True)
    mean = sum(r["score"] for r in scored) / len(scored)
    flagged = [r["name"] for r in scored if r["score"] < mean * 0.75]
    return {"ranked": scored, "mean_score": round(mean, 3), "flagged_for_review": flagged,
            "monitoring": {"drift_check": "compare weekly mean and flagged share", "guardrail": "human review before action"}}

if __name__ == "__main__":
    print(json.dumps(analyse(), indent=2))
