"""Accounts, sessions, stored checks, submissions, reviews and audit trail (SQLite)."""
import sqlite3, hashlib, hmac, os, secrets, json, time, re
from contextlib import closing
PATH = os.environ.get("FG_DB", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "storage", "fieldguard.db"))
HITS = {}

def q(sql, a=()):
    with closing(sqlite3.connect(PATH, timeout=10)) as c, c:
        cur = c.execute(sql, a)
        return cur.fetchall() if cur.description else cur.lastrowid

for t in ("users(id INTEGER PRIMARY KEY, name TEXT UNIQUE, salt BLOB, hash BLOB, role TEXT)",
          "sessions(token TEXT PRIMARY KEY, uid INTEGER, expires REAL)",
          "checks(id INTEGER PRIMARY KEY, uid INTEGER, data TEXT)",
          "reports(id INTEGER PRIMARY KEY, uid INTEGER, ref TEXT, data TEXT, status TEXT, at TEXT)",
          "assigns(id INTEGER PRIMARY KEY, worker TEXT, task TEXT, site TEXT, at TEXT)",
          "templates(job TEXT, task TEXT, steps TEXT, UNIQUE(job,task))",
          "audit(id INTEGER PRIMARY KEY, report INTEGER, who TEXT, action TEXT, comment TEXT, at TEXT)"):
    q("CREATE TABLE IF NOT EXISTS " + t)

now = lambda: time.strftime("%Y-%m-%d %H:%M:%S")
digest = lambda pw, salt: hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 200_000)
th = lambda t: hashlib.sha256(t.encode()).hexdigest()

def limited(key, most):
    recent = [t for t in HITS.get(key, []) if time.time() - t < 60]
    HITS[key] = recent + [time.time()]
    return len(recent) >= most

def add_user(name, pw, role="worker"):
    if not re.fullmatch(r"[\w.\-]{3,30}", name) or len(pw) < 8:
        raise ValueError("Username: 3 to 30 characters. Password: at least 8.")
    salt = os.urandom(16)
    try: q("INSERT INTO users(name,salt,hash,role) VALUES(?,?,?,?)", (name, salt, digest(pw, salt), role))
    except sqlite3.IntegrityError: raise ValueError("That username is taken.")

def login(name, pw):
    row = q("SELECT id,salt,hash FROM users WHERE name=?", (name,))
    if not row or not hmac.compare_digest(digest(pw, row[0][1]), row[0][2]):
        raise ValueError("Wrong username or password.")
    token = secrets.token_urlsafe(32)
    q("INSERT INTO sessions VALUES(?,?,?)", (th(token), row[0][0], time.time() + 8 * 3600))
    return token

def user(token):
    r = q("SELECT u.id,u.name,u.role FROM sessions s JOIN users u ON u.id=s.uid WHERE token=? AND expires>?", (th(token), time.time()))
    return dict(zip(("id", "name", "role"), r[0])) if r else None

def logout(token): q("DELETE FROM sessions WHERE token=?", (th(token),))

def save_check(u, item, note, photos, result):
    imgs = [p.get("data", "") for p in photos[:3]]
    if any(i and not re.fullmatch(r"data:image/jpeg;base64,[A-Za-z0-9+/=]+", i) for i in imgs):
        raise ValueError("Invalid photo.")
    return q("INSERT INTO checks(uid,data) VALUES(?,?)", (u["id"], json.dumps({**result, "item": item, "note": note, "images": imgs})))

def submit(u, b):
    if u["role"] != "worker": raise PermissionError
    items = []
    for x in b["items"][:30]:  # results come from the server's records, not the browser
        row = q("SELECT data FROM checks WHERE id=? AND uid=?", (x.get("check") or 0, u["id"]))
        d = json.loads(row[0][0]) if row else {}
        if d and d["item"] != f"{b['task']}: {x['item']}": d = {}
        items.append({**(d or {"status": "Pending", "issues": ["Step not checked"]}), "item": x["item"]})
    if q("SELECT 1 FROM reports WHERE uid=? AND ref=? AND status='Submitted'", (u["id"], str(b["ref"]))):
        raise ValueError("This inspection is already submitted.")
    data = {"task": str(b["task"]), "job": str(b.get("job", "")), "document": str(b.get("document", ""))[:20000], "items": items}
    rid = q("INSERT INTO reports(uid,ref,data,status,at) VALUES(?,?,?,?,?)", (u["id"], str(b["ref"]), json.dumps(data), "Submitted", now()))
    q("INSERT INTO audit(report,who,action,comment,at) VALUES(?,?,?,?,?)", (rid, u["name"], "Submitted", "", now()))
    return rid

def reports(u):
    where, a = ("", ()) if u["role"] != "worker" else ("WHERE r.uid=?", (u["id"],))
    rows = q(f"SELECT r.id,r.ref,u.name,r.status,r.at,r.data FROM reports r JOIN users u ON u.id=r.uid {where} ORDER BY r.id DESC LIMIT 500", a)
    return [{"id": i, "ref": ref, "worker": w, "status": s, "at": at, **json.loads(d),
             "audit": q("SELECT who,action,comment,at FROM audit WHERE report=? ORDER BY id", (i,))} for i, ref, w, s, at, d in rows]

def review(u, rid, action, comment):
    if u["role"] != "expert": raise PermissionError
    if action not in ("Documentation approved", "Rejected", "More evidence requested", "Escalated") or not comment.strip():
        raise ValueError("Choose a decision and write a comment.")
    if not q("SELECT 1 FROM reports WHERE id=? AND status IN ('Submitted','Escalated')", (rid,)):
        raise ValueError("This report has already been decided.")
    q("UPDATE reports SET status=? WHERE id=?", (action, rid))
    q("INSERT INTO audit(report,who,action,comment,at) VALUES(?,?,?,?,?)", (rid, u["name"], action, comment[:2000], now()))

def templates():
    return [{"job": j, "task": t, "steps": json.loads(s)} for j, t, s in q("SELECT job,task,steps FROM templates")]

def add_template(u, b):
    if u["role"] != "admin": raise PermissionError
    job, task = str(b["job"]).strip()[:60], str(b["task"]).strip()[:80]
    steps = [s.strip()[:80] for s in b["steps"] if s.strip()][:30]
    if not (job and task and steps): raise ValueError("Enter occupation, task and at least one step.")
    q("INSERT OR REPLACE INTO templates VALUES(?,?,?)", (job, task, json.dumps(steps)))

def set_role(u, name, role):
    if u["role"] != "admin": raise PermissionError
    if role not in ("worker", "expert", "supervisor", "admin") or name == u["name"]: raise ValueError("Invalid role change.")
    if not q("SELECT 1 FROM users WHERE name=?", (name,)): raise ValueError("No such user.")
    q("UPDATE users SET role=? WHERE name=?", (role, name))

STAFF = ("supervisor", "admin")

def assign(u, b):
    if u["role"] not in STAFF: raise PermissionError
    worker, task, site = (str(b.get(k, "")).strip()[:80] for k in ("worker", "task", "site"))
    if not (task and site): raise ValueError("Enter a worker, task and site.")
    if not q("SELECT 1 FROM users WHERE name=? AND role='worker'", (worker,)): raise ValueError("No worker with that username.")
    q("INSERT INTO assigns(worker,task,site,at) VALUES(?,?,?,?)", (worker, task, site, now()))

def assignments(u):
    """Workers see their own; supervisors and admins see the team. Status follows the latest matching report."""
    if u["role"] == "expert": raise PermissionError
    where, a = ("WHERE worker=?", (u["name"],)) if u["role"] == "worker" else ("", ())
    out, done = [], reports(u)
    for i, w, task, site, at in q(f"SELECT * FROM assigns {where} ORDER BY id DESC LIMIT 300", a):
        hit = next((r for r in done if r["worker"] == w and r["task"] == task and r["at"] >= at), None)
        out.append({"worker": w, "task": task, "site": site, "at": at, "status": hit["status"] if hit else "Not submitted"})
    return out
