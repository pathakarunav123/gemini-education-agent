import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app.agents import admission_counsellor, attendance_report, fee_agent, voice_call_simulation


class TestAgents(unittest.TestCase):
    def test_admission_recommends_ai_course(self):
        r = admission_counsellor("I want AI and coding")
        self.assertEqual(r["action"], "recommend")

    def test_admission_books_visit(self):
        self.assertEqual(admission_counsellor("book a campus visit")["action"], "book_visit")

    def test_fee_pending_with_loan_steps(self):
        r = fee_agent("S002")
        self.assertEqual(r["pending"], 30000)
        self.assertTrue(r["loan_steps"])

    def test_attendance_report(self):
        r = attendance_report("S001")
        self.assertEqual(r["present"], 5)
        self.assertIn("Weekly update", r["parent_message"])

    def test_voice_simulation_summary(self):
        r = voice_call_simulation("outreach", ["yes interested", "no", "good"])
        self.assertEqual(r["positive"], 2)


if __name__ == "__main__":
    unittest.main()
