"""Evaluates the note-reading rules against a naive baseline. Writes docs/EVALUATION.md."""
import sys, time, pathlib
ROOT = pathlib.Path(__file__).parents[1]; sys.path.insert(0, str(ROOT/"backend"/"app"))
from services.inspection_rules import read
CASES = [("English","Tap joint is leaking","fault"),("English","Valve is fine","ok"),("English","No leak here","ok"),
("English","Water is dripping from the joint","fault"),("English","Valve is fine but pipe is cracked","conflict"),("English","Maybe it leaks","unclear"),
("English","Is this safe to use","escalate"),("English","There is a puddle below","fault"),("Hindi","पाइप लीक","fault"),("Hindi","वाल्व ठीक है","ok"),
("Hindi","पानी टपक रहा है","fault"),("Bengali","পাইপ লিক","fault"),("Bengali","ভালভ ঠিক আছে","ok"),("Bengali","জল চুইয়ে পড়ছে","fault"),
("Mixed","pipe leak ho raha hai","fault"),("Mixed","valve theek hai","ok"),("Mixed","pani tapak raha hai","fault"),("Mixed","joint se paani nikal raha hai","fault")]
NEW = [("English","The pipe has a crack","fault"),("English","Everything looks normal","ok"),("English","Water coming out of the wall","fault"),
("Hindi","नल खराब है","fault"),("Hindi","पानी बह रहा है","fault"),("Bengali","পাইপ ভাঙা","fault"),("Bengali","কল থেকে জল পড়ছে","fault"),
("Mixed","valve thik ache","ok"),("Mixed","tap se water beh raha hai","fault"),("Mixed","koi leak nahi hai","ok")]
fails = [n for _, n, e in NEW if read(n) != e]
base = lambda s: "fault" if "leak" in s.lower() else "ok"
t = time.perf_counter(); got = [read(n) for _, n, _ in CASES]; ms = (time.perf_counter()-t)*1000/len(CASES)
hit = sum(g == c[2] for g, c in zip(got, CASES)); b = sum(base(c[1]) == c[2] for c in CASES)
rows = "\n".join(f"| {l} | {n} | {e} | {g} | {'pass' if g == e else '**FAIL**'} |" for (l, n, e), g in zip(CASES, got))
(ROOT/"docs"/"EVALUATION.md").write_text(f"""# Evaluation: note-reading rules

Rules: {hit}/{len(CASES)} correct. Baseline (fault if the text contains "leak"): {b}/{len(CASES)}.
Average time per note: {ms:.3f} ms. Model cost in demo mode: 0.

| Language | Note | Expected | Got | Result |
|---|---|---|---|---|
{rows}

## Second set, not used to choose words
{len(NEW)-len(fails)}/{len(NEW)} correct. Failed: {"; ".join(fails) or "none"}.
Written by the developers, so it is not an independent test.

## Limits
- The cases were written by the developers, not collected from workers, and some words were added after seeing early misses.
- Typed text only. Speech recognition, noise and accents are not yet measured.
- AI photo checks, their response time and cost are not yet measured.
""", encoding="utf-8")
print(hit, len(CASES), b, [c[1] for c, g in zip(CASES, got) if g != c[2]]); print('second set', len(NEW)-len(fails), len(NEW))