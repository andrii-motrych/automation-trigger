# Automation Trigger

![Automation Trigger logo](logo.svg)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Home Assistant 2026.11+](https://img.shields.io/badge/Home%20Assistant-2026.11%2B-41BDF5.svg)](https://www.home-assistant.io/)

A virtual device for Home Assistant. Each item you add becomes a device
with a switch (or a toggle button) — turning it on runs one of your
existing automations, turning it off runs another.

Use it for things that have no physical switch: Christmas decorations,
Movie mode, "everyone's home" scenes, or any pair of automations you
want on a dashboard button. No cloud, no extra account, no YAML.

Requires Home Assistant **2026.11 or newer**. It installs through the
built-in **Marketplace** (Settings → Marketplace) — HACS is not needed
and does not run on 2026.11+.

<!-- ha-marketplace:exclude-start -->

## Install

1. In Home Assistant, go to **Settings → Marketplace → Add from link**
   and paste `https://github.com/andrii-motrych/automation-trigger`,
   then **Add**.
2. Open the **Automation Trigger** repository page and select
   **Install**, then restart Home Assistant when prompted.
3. Go to **Settings → Devices & Services → Add Integration →
   Automation Trigger** (it is also listed under Helpers).
4. Fill in the form:
   - **Device name** — the name shown in Devices, e.g. "Movie mode".
   - **Type** — "On/Off switch" or "Toggle".
   - **Automation for ON state** — pick one of your automations.
   - **Automation for OFF state** — pick one of your automations.
   - Pick at least one automation, and not the same one for both.

<details>
<summary>Manual install (fallback only)</summary>

Copy the `custom_components/automation_trigger` folder into your Home
Assistant config folder, so you get
`/config/custom_components/automation_trigger/` (same place your
`configuration.yaml` lives), then restart Home Assistant and add the
integration as in step 3 above. A manual install does not get
Marketplace updates.
</details>

<!-- ha-marketplace:exclude-end -->

## Entities

Each item creates one device. What you get depends on the type:

| Type | Entities | Description |
| --- | --- | --- |
| On/Off switch | `switch.<device>` | Persistent on/off state. |
| Toggle | `button.<device>` | Press to flip on → off → on. |
| Toggle | `binary_sensor.<device>_state` | Current state, named "<device> state", different icon so it is easy to tell apart from the button. |

Both the switch and the state sensor carry these attributes, useful
when something did not run as expected:

| Attribute | Meaning |
| --- | --- |
| `on_automation` | Entity ID run when turned on. |
| `off_automation` | Entity ID run when turned off. |
| `last_triggered` | When an automation was last triggered from this item. |
| `last_triggered_automation` | Which automation that was. |

## Types

- **On/Off switch** — a switch entity with a persistent on/off state.
  Turn it on → the ON automation runs. Turn it off → the OFF automation
  runs. State survives a restart (restored, no automation runs on restore).
- **Toggle** — a button plus a binary sensor showing the current state.
  Each press flips on → off → on. Pressing it when off runs the ON
  automation; pressing it when on runs the OFF automation. The button is
  named after the device, and the state sensor is named "<device> state"
  with a different icon, so the two are easy to tell apart.

## Example

Christmas decorations as a toggle, Movie mode as a switch:

```yaml
# Dashboard — a tile for the switch, a button for the toggle
type: tile
entity: switch.movie_mode
name: Movie mode
```

```yaml
type: button
entity: button.inside_christmas_decorations
name: Christmas decorations
```

Or trigger it from another automation — turning the switch on runs
its ON automation, so `switch.turn_on` on `switch.movie_mode` is
enough; you do not need to call the underlying automation directly.

## Changing the automations later

Open the item (Settings → Devices & Services → Automation Trigger →
Configure) and pick different automations. The item reloads.

The device **name and type cannot be changed** after creation — to
change them, delete the item and add it again. Entity IDs used in
dashboards and automations will change, so update those too.

## Troubleshooting

- **The switch will not flip, or flips back.** The linked automation
  was probably deleted or renamed. Check the switch's
  `on_automation` / `off_automation` attributes, re-pick the
  automation under Configure, and check Settings → System → Logs for
  "Automation Trigger … no longer exists". The switch deliberately
  stays in its old state when the automation cannot run, instead of
  pretending it ran.
- **Nothing happens when I turn it on again.** Turning a switch on
  when it is already on does nothing — toggle it off and on again to
  re-run the ON automation. A toggle button always flips, so pressing
  it always runs something.
- **The automation ran even though it is switched off / its
  conditions were false.** That is by design: the chosen automations
  are run with `automation.trigger` (`skip_condition: true`), so their
  actions run even if the automation itself is switched off or its
  conditions would not pass.
- **After a restart the state came back but nothing ran.** Also by
  design: state is restored, no automation runs on restore.
- **I do not see it in the Integrations tab.** It is a helper
  integration, so it lives under Settings → Devices & Services →
  Helpers — the same place as input_boolean and timers. The device
  itself is in Settings → Devices & Services → Devices.

## Notes

- Add as many items as you like — one per device.
- The integration icon shown in Home Assistant comes from the
  `custom_components/automation_trigger/brand/` folder (`icon.png`,
  `logo.png` and their `@2x` versions).
