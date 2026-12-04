# Automation Trigger

A virtual device for Home Assistant. Each item you add becomes a device
with a switch (or a toggle button) — turning it on runs one of your
existing automations, turning it off runs another.

- **On/Off switch** — `switch.<device>`, persistent on/off state.
- **Toggle** — `button.<device>` to flip it, plus
  `binary_sensor.<device>_state` showing the current state.

Pick at least one automation for on and/or off. The automations run
with `automation.trigger`, so they run even if switched off or their
conditions would not pass. State survives a restart, with no
automation running on restore.

Requires Home Assistant 2026.11 or newer, installed through the
built-in Marketplace.
