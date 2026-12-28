"""Presentation mode: sample data in storage/demo.db, then start the app."""
import os, sys, runpy, pathlib
root = pathlib.Path(__file__).resolve().parent
os.environ["FG_DB"] = str(root / "storage" / "demo.db")
sys.path.insert(0, str(root / "backend" / "app"))
import database as db
from services.inspection_rules import validate

PW = "demo12345"
if not db.q("SELECT 1 FROM users"):
    for name, role in [("worker", "worker"), ("expert", "expert"), ("admin", "admin")]:
        db.add_user(name, PW, role)
    w, e = db.user(db.login("worker", PW)), db.user(db.login("expert", PW))
    samples = [("Electrician", "Wiring inspection", "Insulation", "insulation damaged", "Escalated"),
               ("Plumber", "Pipeline inspection", "Joints", "joint leaking", None),
               ("Farmer", "Irrigation inspection", "Channels", "channel blocked", "More evidence requested"),
               ("Electrician", "Equipment maintenance", "Condition", "condition good", "Documentation approved"),
               ("Cleaner", "Cleaning record", "After", "done", None)]
    for n, (job, task, step, note, decision) in enumerate(samples, 1):
        check = db.save_check(w, f"{task}: {step}", note, [], validate(note, None, "unclear"))
        rid = db.submit(w, {"ref": f"DEMO-{n}", "task": task, "job": job, "items": [{"item": step, "check": check}]})
        if decision: db.review(e, rid, decision, "Sample comment for the demo.")
print(f"Demo accounts: worker, expert, admin. Password: {PW}")
runpy.run_path(str(root / "backend" / "app" / "main.py"), run_name="__main__")
