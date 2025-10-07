# backend/nlp_utils.py
import re
from typing import Tuple, Dict, List
import spacy

# Use a light model here as placeholder. Replace with legal-specific model in production.
try:
    nlp = spacy.load("en_core_web_sm")
except Exception:
    # lazy: if not installed, fallback to blank model
    nlp = spacy.blank("en")

def extract_entities_and_clauses(text: str) -> Tuple[Dict, List[Dict]]:
    """
    Simple NER + clause segmentation for contracts.
    Returns a dict of entities and list of clauses with categories.
    """
    doc = nlp(text)
    entities = {
        "parties": [],
        "effective_date": None,
        "termination_date": None,
        "payment_terms": None,
    }

    # Extract orgs / persons as parties (heuristic)
    for ent in doc.ents:
        if ent.label_ in ("ORG", "PERSON") and len(ent.text) > 2:
            if ent.text not in entities["parties"]:
                entities["parties"].append(ent.text)
        if ent.label_ == "DATE" and not entities["effective_date"]:
            # first date we treat as effective_date heuristically
            entities["effective_date"] = ent.text

    # Try simple payment terms extraction
    payment_regex = re.search(r"(net\s*\d{1,3}\s*days|payment[s]?\s*due\s*in\s*\d{1,3}\s*days|\$\s*\d+[,\d]*)", text, re.IGNORECASE)
    if payment_regex:
        entities["payment_terms"] = payment_regex.group(0)

    # Clause segmentation: split by blank lines or section headers (heuristic)
    raw_clauses = re.split(r"\n{2,}|\n(?=[A-Z][A-Za-z ]{1,80}:)", text)
    clauses = []
    for c in raw_clauses:
        s = c.strip()
        if len(s) < 40:
            continue
        lower = s.lower()
        category = "Other"
        if "confidential" in lower or "non-disclos" in lower:
            category = "Confidentiality"
        elif "termination" in lower:
            category = "Termination"
        elif "liabil" in lower or "limitation of liability" in lower:
            category = "Liability"
        elif "indemn" in lower:
            category = "Indemnity"
        elif "force majeure" in lower:
            category = "Force Majeure"
        clauses.append({"text": s[:4000], "category": category})
    return entities, clauses
