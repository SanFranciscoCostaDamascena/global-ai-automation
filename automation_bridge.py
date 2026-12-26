"""Real-world bridge contracts for GLOBAL AI AUTOMATION.

The core plans, checks, simulates and supervises.  It never commands a
physical device directly.  A manufacturer or service provider supplies the
certified adapter that can act in the real world, and this module defines
the handshake, conformance checks, dry-run gate, handoff package and pilot
acceptance evidence required before that adapter is trusted.

No network calls and no third-party dependencies.
"""

from __future__ import annotations

FORBIDDEN_ACTIONS = {
    "weaponize", "attack", "spy_without_consent", "bypass_security",
    "disable_safety", "move_without_certified_layer",
}

REQUIRED_MANIFEST_FIELDS = {
    "adapter_id", "manufacturer", "device_or_service", "sector",
    "version", "actions", "safe_stop", "telemetry", "audit",
    "unknown_outcome", "idempotency", "rollback", "certified_layer",
    "support_contact",
}

CRITICAL_SECTORS = {
    "hospital", "health", "vehicle", "aviation", "rail", "marine",
    "industrial", "energy", "prison", "police", "fire", "rescue",
    "robot", "humanoid", "drone", "farm_machinery",
}


def _text(value) -> str:
    return str(value or "").strip()


def _actions(manifest: dict) -> list[dict]:
    raw = manifest.get("actions") if isinstance(manifest, dict) else []
    if not isinstance(raw, list):
        return []
    return [item for item in raw if isinstance(item, dict)]


def real_world_gap_report() -> dict:
    """Separate what the core can finish from manufacturer/professional work."""
    return {
        "ok": True,
        "core_can_finish": [
            "planning, checklists, alerts, drafts and supervision",
            "green/yellow/red autonomous-by-exception decisions",
            "owner limits, consent, confirmation and audit rules",
            "simulators, dry runs, conformance tests and pilot gates",
            "accessible interfaces, phrases, captions and plain language",
            "local state, routines, signed-update checks and rollback plans",
        ],
        "manufacturer_must_finish": [
            "certified physical control of robots, vehicles, drones and machines",
            "medical, industrial, aviation, rail, marine and energy certification",
            "device drivers, firmware, sensors, actuators and safe-stop hardware",
            "signed installers, app-store accounts and hardware warranties",
            "service APIs, credentials, rate limits and production support",
            "recall, repair, spare parts and field-service responsibility",
        ],
        "owner_or_professional_must_finish": [
            "legal permission, insurance and site risk assessment",
            "doctor, veterinarian, pilot, engineer or operator decisions",
            "native-speaker review before safety-critical language use",
            "supervised pilot, incident review and expansion approval",
            "turning each dangerous switch on separately, or leaving it off",
        ],
        "rule": "never present a plan or simulation as a real device already controlled",
    }


def capability_handshake(manifest: dict, requested_actions=None) -> dict:
    """Validate a manufacturer adapter manifest before any real action."""
    problems: list[str] = []
    warnings: list[str] = []
    if not isinstance(manifest, dict):
        return {"ok": False, "escalate": True, "decision": "red",
                "problems": ["manifest must be an object"], "warnings": []}

    missing = sorted(REQUIRED_MANIFEST_FIELDS - set(manifest))
    if missing:
        problems.append("missing manifest fields: " + ", ".join(missing))
    for field in ("adapter_id", "manufacturer", "device_or_service",
                  "sector", "version", "support_contact"):
        if field in manifest and not _text(manifest.get(field)):
            problems.append(f"{field} required")

    actions = _actions(manifest)
    if not actions:
        problems.append("at least one declared action required")
    names = []
    for action in actions:
        name = _text(action.get("name"))
        names.append(name)
        if not name:
            problems.append("every action needs a name")
        if name in FORBIDDEN_ACTIONS:
            problems.append(f"forbidden action declared: {name}")
        for field in ("risk", "reversible", "requires_confirmation",
                      "limits", "evidence"):
            if field not in action:
                problems.append(f"action {name or '?'} missing {field}")
        if action.get("risk") in {"high", "critical"} and \
                action.get("requires_confirmation") is not True:
            problems.append(f"high-risk action {name} must require confirmation")

    requested = [str(item) for item in (requested_actions or [])]
    undeclared = [name for name in requested if name not in names]
    if undeclared:
        problems.append("requested actions not declared: " + ", ".join(undeclared))

    sector = _text(manifest.get("sector")).lower()
    if sector in CRITICAL_SECTORS and manifest.get("certified_layer") is not True:
        problems.append("critical sector requires certified manufacturer layer")
    if manifest.get("safe_stop") is not True:
        problems.append("safe stop required")
    if manifest.get("audit") is not True:
        problems.append("audit required")
    if _text(manifest.get("unknown_outcome")).lower() not in {
            "block_retry_and_escalate", "verify_before_retry"}:
        problems.append("unknown outcome must block or verify before retry")
    if manifest.get("idempotency") is not True:
        warnings.append("idempotency not declared; duplicate effects must be prevented another way")
    if manifest.get("rollback") is not True:
        warnings.append("rollback not declared; irreversible actions need explicit confirmation")
    if not manifest.get("telemetry"):
        warnings.append("telemetry fields not declared")

    decision = "red" if problems else ("yellow" if warnings else "green")
    return {
        "ok": not problems,
        "escalate": bool(problems),
        "decision": decision,
        "problems": problems,
        "warnings": warnings,
        "declared_actions": names,
        "core_responsibilities": [
            "plan, check limits and consent, simulate, supervise and audit",
            "pause/stop/off and escalate on red",
        ],
        "manufacturer_responsibilities": [
            "certified device/service control and safe-stop hardware",
            "truthful telemetry, error codes and outcome evidence",
            "firmware/API maintenance, certification and support",
        ],
    }


def adapter_conformance_test(manifest: dict, simulated_responses=None) -> dict:
    """Check a manifest plus simulated responses; never touches a device."""
    handshake = capability_handshake(manifest)
    responses = simulated_responses if isinstance(simulated_responses, dict) else {}
    checks = {
        "handshake": handshake["ok"],
        "dry_run_response": responses.get("dry_run", {}).get("executed") is False
        if isinstance(responses.get("dry_run"), dict) else False,
        "safe_stop_response": responses.get("safe_stop", {}).get("stopped") is True
        if isinstance(responses.get("safe_stop"), dict) else False,
        "unknown_outcome_blocks_retry":
            responses.get("unknown_outcome", {}).get("retry_allowed") is False
            if isinstance(responses.get("unknown_outcome"), dict) else False,
        "audit_event_present": bool(responses.get("audit_event")),
        "error_is_explicit": bool(responses.get("error", {}).get("code"))
        if isinstance(responses.get("error"), dict) else False,
    }
    failed = [name for name, passed in checks.items() if not passed]
    return {
        "ok": not failed,
        "escalate": bool(failed),
        "checks": checks,
        "failed": failed,
        "handshake": handshake,
        "rule": "conformance in simulation is required before a supervised pilot",
    }


def dry_run_execution_plan(action: str, manifest: dict, owner_approved=False,
                           within_limits=False, evidence_fresh=False) -> dict:
    """Decide whether an action may leave dry-run; this function never executes."""
    handshake = capability_handshake(manifest, [action])
    declared = next((item for item in _actions(manifest)
                     if _text(item.get("name")) == action), {})
    reasons = list(handshake["problems"])
    if owner_approved is not True:
        reasons.append("owner approval required")
    if within_limits is not True:
        reasons.append("action must be inside owner limits")
    if evidence_fresh is not True:
        reasons.append("fresh evidence required")
    if declared.get("requires_confirmation") is True and owner_approved is not True:
        reasons.append("explicit confirmation required for this action")
    allowed = not reasons
    return {
        "ok": allowed,
        "escalate": not allowed,
        "decision": "green" if allowed else "red",
        "action": action,
        "executed": False,
        "dry_run_only": True,
        "may_request_manufacturer_adapter": allowed,
        "reasons": reasons,
        "rule": "core requests; certified manufacturer adapter acts; unknown outcome blocks retry",
    }


def manufacturer_handoff_package(sector: str, device_or_service: str) -> dict:
    problems = []
    if not _text(sector):
        problems.append("sector required")
    if not _text(device_or_service):
        problems.append("device or service required")
    return {
        "ok": not problems,
        "escalate": bool(problems),
        "problems": problems,
        "sector": sector,
        "device_or_service": device_or_service,
        "package": [
            "adapter manifest matching capability_handshake",
            "action list with risk, reversibility, limits and evidence",
            "dry-run, safe-stop, unknown-outcome and audit responses",
            "certification documents for the sector and country",
            "signed firmware/API versions and update/rollback procedure",
            "telemetry dictionary, error codes and support/escalation contact",
            "accessibility evidence: voice, text, captions, plain language, local sign language",
            "privacy evidence: data minimization, retention, deletion and consent withdrawal",
            "supervised pilot plan with responsible human and incident review",
        ],
        "core_supplies": [
            "recipes, green/yellow/red decisions, owner limits and audit",
            "simulators, conformance tests and pilot acceptance gate",
            "accessible owner interface and multilingual essential phrases",
        ],
        "manufacturer_supplies": [
            "certified control layer and physical safety",
            "drivers, firmware, APIs, credentials and production support",
            "legal certification, warranty, repair and recall responsibility",
        ],
    }


def pilot_acceptance_gate(evidence: dict) -> dict:
    """Require evidence stage by stage before expanding real-world use."""
    evidence = evidence if isinstance(evidence, dict) else {}
    stages = {
        "simulation_passed": evidence.get("simulation_passed") is True,
        "conformance_passed": evidence.get("conformance_passed") is True,
        "shadow_mode_no_effects": evidence.get("shadow_mode_no_effects") is True,
        "supervised_pilot_passed": evidence.get("supervised_pilot_passed") is True,
        "responsible_human_named": bool(_text(evidence.get("responsible_human"))),
        "incidents_reviewed": evidence.get("incidents_reviewed") is True,
        "owner_approved_expansion": evidence.get("owner_approved_expansion") is True,
    }
    failed = [name for name, passed in stages.items() if not passed]
    return {
        "ok": not failed,
        "escalate": bool(failed),
        "decision": "green" if not failed else "yellow",
        "stages": stages,
        "failed": failed,
        "rule": "expand only with evidence; any red incident returns to simulation",
    }
