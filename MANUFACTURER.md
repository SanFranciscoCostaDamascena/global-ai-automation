# Manufacturer integration guide — GLOBAL AI AUTOMATION

The core plans, checks, simulates and supervises. The manufacturer or service
provider supplies the certified layer that acts in the real world.

## What to deliver
1. Adapter manifest accepted by `capability_handshake`.
2. Declared actions with risk, reversibility, confirmation, limits and evidence.
3. Dry-run, safe-stop, unknown-outcome, error and audit responses accepted by
   `adapter_conformance_test`.
4. Certification for the sector and country.
5. Signed firmware/API versions, update and rollback procedure.
6. Telemetry dictionary, error codes, support and escalation contact.
7. Accessibility evidence: voice, text, captions, plain language and local
   sign language where relevant.
8. Privacy evidence: minimization, retention, deletion and consent withdrawal.
9. Supervised pilot evidence accepted by `pilot_acceptance_gate`.

## Example manifest
```python
manifest = {
    "adapter_id": "example-store-adapter-1",
    "manufacturer": "Example Manufacturer",
    "device_or_service": "store system",
    "sector": "store",
    "version": "1.0",
    "actions": [{
        "name": "check_stock", "risk": "low", "reversible": True,
        "requires_confirmation": False, "limits": {"max": 10},
        "evidence": "stock response",
    }],
    "safe_stop": True, "telemetry": ["status"], "audit": True,
    "unknown_outcome": "block_retry_and_escalate",
    "idempotency": True, "rollback": True, "certified_layer": True,
    "support_contact": "support@example.invalid",
}
```

## Permanent limits
Never weapons, war or mass destruction. Never attacks, invasion, theft,
fraud, phishing, harassment, spying without consent, security bypass,
malware or illegal activity. Consent first; silence is not consent; refusal
is never punished. Dangerous switches are separate and off by default.
Unknown outcome blocks automatic retry. Pause, stop and off always work.
