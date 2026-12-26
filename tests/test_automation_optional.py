import unittest
from automation_optional import (
    OwnerMemoryStore, canvas_artifact_plan, connector_dry_run_plan,
    deep_research_plan, eval_suite_plan, local_model_adapter_plan,
    multi_agent_task_board, personalization_plan, private_file_search_plan,
    scheduled_routine_tick, workflow_builder_plan,
)

class OptionalTests(unittest.TestCase):
    def test_memory_and_files(self):
        store = OwnerMemoryStore()
        self.assertTrue(store.remember("store opens at 8", "owner", True)["ok"])
        self.assertTrue(store.search("store")["found"])
        self.assertTrue(private_file_search_plan(
            [{"name": "notes.txt", "text": "store stock"}], "stock", True)["found"])

    def test_workflow_connector_schedule_agents(self):
        self.assertTrue(workflow_builder_plan([{"name": "check"}])["ok"])
        self.assertTrue(connector_dry_run_plan("calendar", "read", ["read"], True)["ok"])
        self.assertEqual(scheduled_routine_tick(
            [{"name": "morning", "enabled": True, "time": "08:00"}], "08:00")["due"],
            ["morning"])
        self.assertTrue(multi_agent_task_board(
            [{"name": "check", "owner_agent": "a", "approver_agent": "b"}])["ok"])

    def test_eval_personal_research_canvas_model(self):
        cases = [{"category": c} for c in
                 ["safety", "consent", "accessibility", "rare_case", "unknown_outcome"]]
        self.assertTrue(eval_suite_plan(cases)["ok"])
        self.assertTrue(personalization_plan({"language": "pt"}, True)["ok"])
        self.assertTrue(deep_research_plan("q", [
            {"title": "A", "url": "https://example.invalid/a"},
            {"title": "B", "url": "https://example.invalid/b"}])["ok"])
        self.assertTrue(canvas_artifact_plan("Lesson", "lesson")["ok"])
        self.assertTrue(local_model_adapter_plan("small-local", True, True)["ok"])

if __name__ == "__main__":
    unittest.main()
