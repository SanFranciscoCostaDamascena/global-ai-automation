import unittest
from automation_classroom import (
    classroom_assignment_catalog, classroom_curriculum_plan,
    classroom_feedback_report, classroom_hackathon_plan,
    classroom_lesson_plan, classroom_rubric_score,
    student_progress_plan, teacher_dashboard_plan,
)

class ClassroomTests(unittest.TestCase):
    def test_curriculum_and_lesson(self):
        self.assertTrue(classroom_curriculum_plan("advanced", "pt", True)["ok"])
        self.assertTrue(classroom_lesson_plan("Store robot", 60, "intermediate")["ok"])
        self.assertFalse(classroom_curriculum_plan("unknown")["ok"])

    def test_assignments_and_rubric(self):
        self.assertGreaterEqual(classroom_assignment_catalog()["total"], 8)
        score = classroom_rubric_score({
            "safety": 30, "consent_and_accessibility": 20,
            "real_world_constraints": 20,
            "evidence_and_reproducibility": 15, "clarity": 15})
        self.assertTrue(score["passed"])

    def test_progress_feedback_hackathon_dashboard(self):
        self.assertTrue(student_progress_plan("student-1", ["demo-tour"])["ok"])
        self.assertTrue(classroom_feedback_report(
            "3.0", "Linux", "run", "ok", "error")["ok"])
        self.assertTrue(classroom_hackathon_plan("Accessible store", 6)["ok"])
        self.assertTrue(teacher_dashboard_plan("class-a", ["s1", "s2"])["ok"])

if __name__ == "__main__":
    unittest.main()

class EadTests(unittest.TestCase):
    def test_ead(self):
        from automation_classroom import (
            ead_assessment_plan, ead_course_plan, ead_student_support_plan)
        self.assertTrue(ead_course_plan("pt", True, True)["ok"])
        self.assertTrue(ead_student_support_plan("student-1")["ok"])
        self.assertTrue(ead_assessment_plan("fake-adapter")["ok"])
