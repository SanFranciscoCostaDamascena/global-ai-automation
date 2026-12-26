# Partial completion plan — GLOBAL AI AUTOMATION for general-purpose use

Goal: turn every partial area into either (a) finished local code, (b) a
manufacturer/provider handoff with conformance tests, or (c) real-world
evidence from pilots. Never claim (b) or (c) is finished without evidence.

## 1. Hero and experimental recipes
- Rank recipes by user value, risk and current depth.
- For each hero: worked examples, invalid input, rare cases, unknown
  outcome, rollback/safe stop, accessibility, adversarial tests.
- Promote experimental -> preview -> stable only with tests + domain review.
- Done when: depth audit shows no hero is a short summary.

## 2. Document and demo translation
- Core catalogs: 53/53 done, native review pending.
- Translate README, ABOUT, INSTALL, TRY_IT, RUNTIME, CLASSROOM,
  MANUFACTURER, GAP_AUDIT and demo by priority languages first.
- Glossary for safety/consent terms; RTL, voice, captions, keyboard and
  screen-reader checks per language.
- Done when: coverage report is exact and native reviewers sign off.

## 3. Real models (voice, vision, computer, media, VLA, world)
- Core keeps contracts, simulators, consent, limits, dry-run and audit.
- Provider/manufacturer supplies the model and certified control layer.
- Conformance suite must pass before any real effect.
- Done when: a named provider/manufacturer passes conformance in shadow
  mode, then a supervised pilot with incident review.

## 4. Publication sync
- Freeze a snapshot, update README/CHANGELOG/demo with real numbers,
  clean-install test, upload, CI green, release, PyPI, verify public pages.
- Done when: public version, SHA, CI, PyPI and demo all match local.

## 5. Real feedback
- Classroom/EAD pilot, small business pilot, accessibility pilot.
- Feedback form without personal data; issue templates; triage weekly.
- Done when: external users report results and fixes land with tests.

## Order
1. Publication sync (people can test the current version).
2. Hero depth + adversarial tests.
3. Document/demo translation by priority.
4. Provider/manufacturer conformance pilots.
5. Real feedback loop, then repeat.
