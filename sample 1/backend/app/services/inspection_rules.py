import re
FAULT = "damage damaged leak leaking crack broken fault rust burnt loose blocked drip drips dripping seepage tapak टपक रिसाव cracked leaks leakage puddle nikal চুইয়ে ক্ষতি লিক ভাঙা क्षति लीक खराब टूटा".split()
GOOD = "ok okay fine good clear intact normal done yes theek thik sahi bhalo ঠিক ভালো ठीक सही".split()
NEG = "nothing never no not nei nai nahi nahin without নেই না नहीं".split()
UNSURE = "maybe unsure pata shayad jani হয়তো शायद".split()
SAFETY = "safe safety certify certified approve নিরাপদ सुरक्षित".split()

def read(note):
    """ok / fault / unclear / conflict / escalate. Keyword rules, no model."""
    words = lambda s: set(re.split(r"[\s.,!?।;:]+", s.lower()))
    all_w = words(note)
    if all_w & set(SAFETY): return "escalate"
    if all_w & set(UNSURE): return "unclear"
    found = set()
    for clause in re.split(r"[,.;।]|\bbut\b|কিন্তু|लेकिन", note.lower()):
        w = words(clause); neg = bool(w & set(NEG))
        if w & set(FAULT): found.add("ok" if neg else "fault")
        elif w & set(GOOD): found.add("fault" if neg else "ok")
    if len(found) > 1: return "conflict"
    return found.pop() if found else "unclear"

def validate(note, photo, seen):
    said, issues = read(note), []
    if not note.strip(): issues.append("Observation missing")
    elif said == "unclear": issues.append("Observation unclear")
    elif said == "conflict": issues.append("Contradiction within the notes")
    elif said == "escalate": issues.append("Safety conclusion needs a qualified expert")
    if not photo: issues.append("Photo missing")
    elif photo["blur"] < 60: issues.append("Photo blurred, retake")
    elif not 40 <= photo["light"] <= 220: issues.append("Photo too dark or bright")
    elif seen == "unclear": issues.append("Photo content not verified")
    if {said, seen} == {"ok", "fault"}: issues.append("Contradiction: note and photo disagree")
    if "fault" in (said, seen): issues.append("Fault reported")
    if any(k in i for i in issues for k in ("expert", "Contradiction", "Fault")): status = "Requires Expert Review"
    elif any("missing" in i or "blurred" in i or "dark" in i for i in issues): status = "Missing Evidence"
    elif issues: status = "Needs Clarification"
    else: status = "Completed"
    return {"said": said, "issues": issues, "status": status}