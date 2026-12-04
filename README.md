# Automation Trigger

![Automation Trigger logo](logo.svg)

A virtual device for Home Assistant. Each item you add becomes a device
with a switch (or a toggle button) — turning it on runs one of your
existing automations, turning it off runs another.

## Install

1. Copy the `custom_components/automation_trigger` folder into your
   Home Assistant config folder, so you get
   `/config/custom_components/automation_trigger/` (same place your
   `configuration.yaml` lives).
2. Restart Home Assistant.
3. Settings → Devices & Services → Add Integration → **Automation Trigger**
   (it is also listed under Helpers).
4. Fill in the form:
   - **Device name** — the name shown in Devices, e.g. "Movie mode".
   - **Type** — "On/Off switch" or "Toggle".
   - **Automation for ON state** — pick one of your automations (optional).
   - **Automation for OFF state** — pick one of your automations (optional).

## Types

- **On/Off switch** — a switch entity with a persistent on/off state.
  Turn it on → the ON automation runs. Turn it off → the OFF automation
  runs. State survives a restart (restored, no automation runs on restore).
- **Toggle** — a button plus a binary sensor showing the current state.
  Each press flips on → off → on. Pressing it when off runs the ON
  automation; pressing it when on runs the OFF automation. The button is
  named after the device, and the state sensor is named "<device> state"
  with a different icon, so the two are easy to tell apart.

## Changing the automations later

Open the item (Settings → Devices & Services → Automation Trigger →
Configure) and pick different automations. The item reloads.

## Notes

- The chosen automations are run with `automation.trigger`, so their
  actions run even if the automation itself is switched off or its
  conditions would not pass.
- Add as many items as you like — one per device.
- The integration icon shown in Home Assistant comes from the
  `custom_components/automation_trigger/brand/` folder (`icon.png`,
  `logo.png` and their `@2x` versions).
