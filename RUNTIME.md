# Runtime, panel and pilots

The core plans, drafts, checks, alerts and supervises. Runtime pieces
make that usable every day without turning dangerous switches on.

## Control panel

`ControlPanelState` holds running/paused/stopped/off, green/yellow/red,
the responsible human on call and an audit trail. Pause, stop and off
are always available. Nobody must watch constantly; red exceptions call
the responsible human.

## Local persistence

`LocalStateStore` saves owner-chosen state as atomic JSON with a SHA-256
checksum. A checksum mismatch escalates instead of trusting bad state.
No cloud account is required.

## Routines and audit

`routine_due_plan` returns enabled routines due at a time and returns
nothing while the panel is paused, stopped or off.
`audit_chain_append` creates a tamper-evident local audit chain.

## Optional real adapters

`optional_adapter_contract` covers Home Assistant, MQTT, ROS 2, store,
business, calendar, email and file boundaries. Adapters live outside
the zero-dependency core, simulate first, use an allowlist, stay dry-run
until the owner enables each action, and never let the core command
physical movement directly.

## Voice and accessibility

`voice_interface_plan` requires explicit consent and a visible
microphone indicator, with voice, text, captions, plain language and
local sign language. Uncertain words are repeated back, not guessed.

## Installers and updates

`installer_plan` covers Windows, macOS, Linux, Android and iOS signed
installers. `signed_update_check` refuses an update whose checksum or
signature fails. Installers never turn dangerous switches on.

## Supervised pilots

`supervised_pilot_plan` stages real-world use: simulate, shadow mode
with no effects, supervised pilot with safe stop, review feedback and
incidents, expand only with evidence. Critical sectors keep qualified
professionals and certified manufacturer layers in command.
