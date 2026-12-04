# Changelog

## 1.0.3 — 2026-12-04

- Config flow now validates the form: at least one automation is
  required, ON and OFF cannot be the same automation, and device
  names must be unique. The same checks apply when changing
  automations later.
- The switch no longer flips its state before the automation runs.
  If the linked automation was deleted, or triggering it fails, the
  state stays as it was and a warning is logged.
- Switch and state sensor now expose `on_automation`,
  `off_automation`, `last_triggered` and
  `last_triggered_automation` attributes.
- README rewritten for the built-in Marketplace (Home Assistant
  2026.11+): Marketplace install first, manual install as a fallback
  only, entity table, dashboard example, troubleshooting.
- Added `info.md`, this changelog, and a `.gitignore`.
- `manifest.json` now lists `documentation`, `issue_tracker` and
  `codeowners`; `hacs.json` now states the minimum Home Assistant
  version (2026.11.0).

## 1.0.2 — 2026-12-04

- Added brand images (`custom_components/automation_trigger/brand/`)
  so the helper icon shows in Home Assistant.

## 1.0.1 — 2026-12-04

- Added the logo.
- Toggle state sensor is now named "<device> state" with a distinct
  icon (`mdi:toggle-switch-variant`), so it is easy to tell apart
  from the press button.

## 1.0.0 — 2026-12-04

- First release. Virtual device with On/Off switch and Toggle types,
  each running a chosen automation on on/off.
