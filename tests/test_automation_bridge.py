import unittest
from automation_bridge import (
    adapter_conformance_test, capability_handshake, dry_run_execution_plan,
    manufacturer_handoff_package, pilot_acceptance_gate, real_world_gap_report,
)

MANIFEST = {
    "adapter_id": "store-adapter-1", "manufacturer": "Example Manufacturer",
    "device_or_service": "store system", "sector": "store", "version": "1.0",
    "actions": [{"name": "check_stock", "risk": "low", "reversible": True,
                 "requires_confirmation": False, "limits": {"max": 10},
                 "evidence": "stock response"}],
    "safe_stop": True, "telemetry": ["status"], "audit": True,
    "unknown_outcome": "block_retry_and_escalate", "idempotency": True,
    "rollback": True, "certified_layer": True,
    "support_contact": "support@example.invalid",
}

class BridgeTests(unittest.TestCase):
    def test_gap_report_separates_manufacturer_work(self):
        report = real_world_gap_report()
        self.assertTrue(report["ok"])
        self.assertTrue(report["manufacturer_must_finish"])

    def test_handshake_green_and_red(self):
        self.assertEqual(capability_handshake(MANIFEST, ["check_stock"])["decision"], "green")
        bad = dict(MANIFEST, safe_stop=False)
        self.assertEqual(capability_handshake(bad)["decision"], "red")

    def test_conformance_and_dry_run(self):
        responses = {
            "dry_run": {"executed": False}, "safe_stop": {"stopped": True},
            "unknown_outcome": {"retry_allowed": False},
            "audit_event": {"id": "a1"}, "error": {"code": "E1"},
        }
        self.assertTrue(adapter_conformance_test(MANIFEST, responses)["ok"])
        plan = dry_run_execution_plan("check_stock", MANIFEST, True, True, True)
        self.assertTrue(plan["ok"])
        self.assertFalse(plan["executed"])

    def test_handoff_and_pilot_gate(self):
        self.assertTrue(manufacturer_handoff_package("store", "store system")["ok"])
        evidence = {
            "simulation_passed": True, "conformance_passed": True,
            "shadow_mode_no_effects": True, "supervised_pilot_passed": True,
            "responsible_human": "Owner", "incidents_reviewed": True,
            "owner_approved_expansion": True,
        }
        self.assertTrue(pilot_acceptance_gate(evidence)["ok"])

if __name__ == "__main__":
    unittest.main()
