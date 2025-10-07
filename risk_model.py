# backend/risk_model.py

def score_risk(entities: dict, clauses: list) -> int:
    """
    Simple rule-based risk scoring. Replace with ML model if needed.
    Scoring heuristics:
      - Missing liability clause -> +25
      - Liability without cap/limit -> +30
      - Missing indemnity -> +20
      - Ambiguous termination language -> +15
      - Large number of clauses -> +5
    """
    score = 0
    liability = [c for c in clauses if c.get("category") == "Liability"]
    if not liability:
        score += 25
    else:
        text = " ".join([c.get("text", "").lower() for c in liability])
        if "cap" not in text and "limit" not in text:
            score += 30

    indemn = [c for c in clauses if c.get("category") == "Indemnity"]
    if not indemn:
        score += 20

    term = [c for c in clauses if c.get("category") == "Termination"]
    if term:
        t = term[0].get("text", "").lower()
        # Detect vague words
        if "reasonable" in t or "may" in t or "subject to" in t:
            score += 15

    if len(clauses) > 20:
        score += 5

    # bound to 0-100
    if score < 0:
        score = 0
    if score > 100:
        score = 100
    return score
