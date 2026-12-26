"""Worked examples for hero recipes. Nothing here has a real effect."""

import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from automation_toolkit import (
    ControlPanelState, LocalStateStore, autonomous_by_exception_decision,
    disability_assistance_plan, essential_phrase_pack, one_button_start,
    store_attendant_robot_plan,
)


print(one_button_start("GLOBAL", "home", responsible_on_call=True,
                       language="Portuguese", country="Brazil"))
print(autonomous_by_exception_decision())
print(autonomous_by_exception_decision(status="transient_error"))
print(autonomous_by_exception_decision(risk="HIGH", reversible=False))
print(disability_assistance_plan(
    "Person", "visual", "Family", responsible_on_call=True,
    communication_preference="voice", consent_confirmed=True))
print(store_attendant_robot_plan(
    "Store", "Owner", responsible_on_call=True, languages=["pt", "en"]))
print(essential_phrase_pack("pt"))

panel = ControlPanelState("GLOBAL")
print(panel.set_mode("paused", "GLOBAL"))
with tempfile.TemporaryDirectory() as folder:
    store = LocalStateStore(folder)
    print(store.save(panel.snapshot()))
    print(store.load())
