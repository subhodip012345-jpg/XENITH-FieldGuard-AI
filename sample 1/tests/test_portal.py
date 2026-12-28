import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "backend" / "app"))
import os, tempfile, threading, json, unittest, urllib.request as u
os.environ["FG_DB"] = os.path.join(tempfile.mkdtemp(), "t.db")
os.environ.pop("ANTHROPIC_API_KEY", None)
import main as app, database as db
S = app.ThreadingHTTPServer(("127.0.0.1", 0), app.H)
app.H.log_message = lambda *a: None
threading.Thread(target=S.serve_forever, daemon=True).start()

def call(path, body, cookie=""):
    req = u.Request(f"http://127.0.0.1:{S.server_port}{path}", json.dumps(body).encode(), {"Cookie": cookie})
    try:
        with u.urlopen(req, timeout=10) as r: return r.status, json.load(r), (r.headers["Set-Cookie"] or "").split(";")[0]
    except u.HTTPError as e: return e.code, json.load(e), ""

class Portal(unittest.TestCase):
    def test_assignments(self):
        db.add_user("super1", "password1", "supervisor")
        s = call("/api/login", {"name": "super1", "password": "password1"})[2]
        w = call("/api/register", {"name": "kiran", "password": "password1"})[2]
        job = {"worker": "kiran", "task": "Line check", "site": "Plant A"}
        self.assertEqual(call("/api/assign", job, w)[0], 403)
        self.assertEqual(call("/api/assign", job, s)[0], 200)
        self.assertEqual(call("/api/assignments", {}, w)[1]["rows"][0]["status"], "Not submitted")

    def test_workflow(self):
        self.assertEqual(call("/api/list", {})[0], 401)
        w = call("/api/register", {"name": "asha", "password": "password1", "role": "expert"})
        self.assertEqual(w[1]["role"], "worker")
        W = w[2]
        check = call("/api/check", {"item": "T: A", "note": "ok", "photos": []}, W)[1]
        body = {"ref": "FG-1", "task": "T", "items": [{"item": "A", "check": check["check"], "status": "Completed"}]}
        rid = call("/api/submit", body, W)[1]["id"]
        decision = {"id": rid, "action": "Documentation approved", "comment": "Seen"}
        self.assertEqual(call("/api/review", decision, W)[0], 403)
        db.add_user("boss", "password2", "expert")
        E = call("/api/login", {"name": "boss", "password": "password2"})[2]
        self.assertEqual(call("/api/list", {}, E)[1]["reports"][0]["items"][0]["status"], "Missing Evidence")
        self.assertEqual(call("/api/review", decision, E)[0], 200)
        self.assertEqual(call("/api/review", decision, E)[0], 400)
        seen = call("/api/list", {}, W)[1]["reports"][0]
        self.assertEqual(len(seen["audit"]), 2)
        self.assertEqual(call("/api/login", {"name": "asha", "password": "wrong-pass"})[0], 400)
        call("/api/logout", {}, W)
        self.assertEqual(call("/api/list", {}, W)[0], 401)
if __name__ == "__main__": unittest.main()
