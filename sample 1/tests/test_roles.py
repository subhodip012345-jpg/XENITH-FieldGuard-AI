import unittest
from test_portal import call, db

class Roles(unittest.TestCase):
    def test_admin_templates_and_pdf(self):
        W = call("/api/register", {"name": "ravi", "password": "password1"})[2]
        task = {"job": "Painter", "task": "Wall check", "steps": ["Surface"]}
        self.assertEqual(call("/api/template", task, W)[0], 403)
        db.add_user("root1", "password3", "admin")
        A = call("/api/login", {"name": "root1", "password": "password3"})[2]
        self.assertEqual(call("/api/template", task, A)[0], 200)
        self.assertEqual(call("/api/templates", {}, W)[1]["templates"][0]["job"], "Painter")
        body = {"ref": "FG-9", "task": "T", "items": [{"item": "A"}]}
        rid = call("/api/submit", body, W)[1]["id"]
        self.assertEqual(call("/api/submit", body, W)[0], 400)
        from services.report_generator import pdf
        self.assertTrue(pdf(db.reports(db.user(A[2:]))[0]).startswith(b"%PDF"))
        other = call("/api/register", {"name": "mina", "password": "password1"})[2]
        self.assertEqual(call("/api/pdf", {"id": rid}, other)[0], 403)
