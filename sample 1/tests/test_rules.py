import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "backend" / "app"))
import unittest
from services.inspection_rules import read, validate
P = {"blur": 500, "light": 120}
class T(unittest.TestCase):
    def test_banglish(self): self.assertEqual(read("Panel ta check korechi, kono visible damage nei."), "ok")
    def test_blur(self): self.assertEqual(validate("ok", {**P, "blur": 5}, "ok")["status"], "Missing Evidence")
    def test_missing_note(self): self.assertIn("Observation missing", validate("", P, "ok")["issues"])
    def test_contradiction(self):
        self.assertEqual(read("no leak, pipe is broken"), "conflict")
        self.assertIn("Contradiction: note and photo disagree", validate("theek hai", P, "fault")["issues"])
    def test_nothing_broken(self): self.assertEqual(read("nothing broken"), "ok")
    def test_safety(self): self.assertEqual(validate("is it safe?", P, "ok")["status"], "Requires Expert Review")
if __name__ == "__main__": unittest.main()
