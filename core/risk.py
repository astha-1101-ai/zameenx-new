"""ZameenX risk logic: rule-based risk checks.
Original scoring rules by Aisha are kept exactly: each red costs 35 points, each yellow 12.
New: every check is also returned as structured data (parameter, severity, message code),
so the UI, the Hindi translation and the PDF can all render the same result.
No Streamlit code here, so it can be tested on its own.
"""
from difflib import SequenceMatcher

from core.data import find_record, load_records  # noqa: F401  (re-exported for old imports)
from core.messages import MESSAGES

RED_PENALTY = 35
YELLOW_PENALTY = 12
HEIRS_YES, HEIRS_UNSURE, HEIRS_NO = "Yes, all heirs agree", "Not sure", "No"
PARAMS = ["owner", "litigation", "mutation", "mortgage", "area", "heirs"]
LEVEL_LABEL = {"Green": "Low", "Yellow": "Medium", "Red": "High"}
NEXT_STEPS = MESSAGES["en"]["steps"]


def name_similarity(a, b):
    return SequenceMatcher(None, str(a).lower().strip(), str(b).lower().strip()).ratio()


def _check(param, severity, code, **params):
    return {"param": param, "severity": severity, "code": code, "params": params,
            "message": MESSAGES["en"]["finding"][code].format(**params)}


def _is(value, expected):
    return str(value).strip().lower() == expected


def assess(record, seller_name, claimed_area, heirs_consent):
    """Return level (Green/Yellow/Red), trust score 0-100, findings, next steps and structured checks."""
    if record is None:
        return _result([_check("record", "red", "not_found")])

    checks = []

    # 1. Is the seller the recorded owner?
    sim = name_similarity(seller_name, record["owner"])
    if sim >= 0.9:
        checks.append(_check("owner", "green", "owner_match", owner=record["owner"]))
    elif sim >= 0.6:
        checks.append(_check("owner", "yellow", "owner_similar", owner=record["owner"]))
    else:
        checks.append(_check("owner", "red", "owner_mismatch", owner=record["owner"]))

    # 2. Court cases
    if _is(record["litigation"], "yes"):
        checks.append(_check("litigation", "red", "lit_yes"))
    else:
        checks.append(_check("litigation", "green", "lit_no"))

    # 3. Mutation (dakhil-kharij)
    if _is(record["mutation_status"], "pending"):
        checks.append(_check("mutation", "yellow", "mut_pending"))
    else:
        checks.append(_check("mutation", "green", "mut_done"))

    # 4. Loan / mortgage
    if _is(record["mortgage"], "yes"):
        checks.append(_check("mortgage", "yellow", "mort_yes"))
    else:
        checks.append(_check("mortgage", "green", "mort_no"))

    # 5. Area check
    rec_area = float(record["area_sqft"])
    if rec_area <= 0:
        checks.append(_check("area", "yellow", "area_unknown"))
    else:
        diff = abs(claimed_area - rec_area) / rec_area
        params = {"diff": f"{diff:.0%}", "area": f"{int(rec_area):,}"}
        if diff > 0.20:
            checks.append(_check("area", "red", "area_bad", **params))
        elif diff > 0.05:
            checks.append(_check("area", "yellow", "area_bad", **params))
        else:
            checks.append(_check("area", "green", "area_ok"))

    # 6. Heir consent
    n = int(record["heirs"])
    if n > 1:
        if heirs_consent == HEIRS_YES:
            checks.append(_check("heirs", "green", "heirs_ok", n=n))
        elif heirs_consent == HEIRS_UNSURE:
            checks.append(_check("heirs", "yellow", "heirs_unsure", n=n))
        else:
            checks.append(_check("heirs", "red", "heirs_missing", n=n))
    else:
        checks.append(_check("heirs", "green", "heirs_single"))

    return _result(checks)


def _result(checks):
    reds = sum(1 for c in checks if c["severity"] == "red")
    yellows = sum(1 for c in checks if c["severity"] == "yellow")
    score = max(0, 100 - RED_PENALTY * reds - YELLOW_PENALTY * yellows)
    level = "Red" if reds else "Yellow" if yellows else "Green"
    return {
        "level": level,
        "level_label": LEVEL_LABEL[level],
        "score": score,
        "findings": [(c["severity"], c["message"]) for c in checks],  # same shape as the original
        "checks": checks,
        "steps": NEXT_STEPS[level],
    }


def record_risk(record):
    """Risk from the record alone (used on the map and homepage): assumes the seller is the
    recorded owner, the claimed area equals the record, and all heirs consent."""
    return assess(record, record["owner"], record["area_sqft"], HEIRS_YES)
