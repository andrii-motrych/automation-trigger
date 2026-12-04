"""Automation Trigger — a virtual device that runs automations on on/off."""

from __future__ import annotations

import logging
from datetime import datetime

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.util import dt as dt_util

_LOGGER = logging.getLogger(__name__)

DOMAIN = "automation_trigger"

CONF_NAME = "name"
CONF_TYPE = "type"
CONF_ON_AUTOMATION = "on_automation"
CONF_OFF_AUTOMATION = "off_automation"

TYPE_SWITCH = "switch"
TYPE_TOGGLE = "toggle"


class AutomationTriggerData:
    """Shared state for one Automation Trigger item."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        self.hass = hass
        self.entry = entry
        self.state = False
        self.last_triggered: datetime | None = None
        self.last_triggered_automation: str | None = None
        self._listeners: set = set()

    @property
    def name(self) -> str:
        return self.entry.data.get(CONF_NAME, "Automation Trigger")

    @property
    def type(self) -> str:
        return self.entry.data.get(CONF_TYPE, TYPE_SWITCH)

    @property
    def on_automation(self) -> str | None:
        return self.entry.options.get(CONF_ON_AUTOMATION) or self.entry.data.get(
            CONF_ON_AUTOMATION
        )

    @property
    def off_automation(self) -> str | None:
        return self.entry.options.get(CONF_OFF_AUTOMATION) or self.entry.data.get(
            CONF_OFF_AUTOMATION
        )

    @property
    def device_info(self) -> DeviceInfo:
        return DeviceInfo(
            identifiers={(DOMAIN, self.entry.entry_id)},
            name=self.name,
            manufacturer="Automation Trigger",
            model="Virtual switch" if self.type == TYPE_SWITCH else "Virtual toggle",
        )

    @property
    def extra_attributes(self) -> dict:
        """Attributes shared by the switch / state sensor, for debugging."""
        return {
            "on_automation": self.on_automation,
            "off_automation": self.off_automation,
            "last_triggered": (
                self.last_triggered.isoformat() if self.last_triggered else None
            ),
            "last_triggered_automation": self.last_triggered_automation,
        }

    def add_listener(self, callback) -> None:
        self._listeners.add(callback)

    def remove_listener(self, callback) -> None:
        self._listeners.discard(callback)

    def _notify(self) -> None:
        for callback in list(self._listeners):
            callback()

    async def async_set_state(self, turn_on: bool, *, trigger: bool = True) -> bool:
        """Set the state; run the matching automation on a real change.

        Returns True if the state changed. The state is only flipped
        after the automation (if any) was triggered successfully, so a
        deleted or failing automation never leaves the switch lying
        about what actually ran.
        """
        if self.state == turn_on:
            return False
        target = self.on_automation if turn_on else self.off_automation
        if trigger and target:
            if self.hass.states.get(target) is None:
                _LOGGER.warning(
                    "Automation Trigger %s: %s automation %s no longer exists, "
                    "state not changed",
                    self.name,
                    "ON" if turn_on else "OFF",
                    target,
                )
                return False
            try:
                await self.hass.services.async_call(
                    "automation",
                    "trigger",
                    {"entity_id": target, "skip_condition": True},
                )
            except Exception as err:  # noqa: BLE001 - report, don't flip state
                _LOGGER.warning(
                    "Automation Trigger %s: failed to trigger %s: %s",
                    self.name,
                    target,
                    err,
                )
                return False
            self.last_triggered = dt_util.utcnow()
            self.last_triggered_automation = target
        self.state = turn_on
        self._notify()
        return True

    async def async_toggle(self) -> bool:
        return await self.async_set_state(not self.state)


def _platforms(entry: ConfigEntry) -> list[Platform]:
    if entry.data.get(CONF_TYPE, TYPE_SWITCH) == TYPE_TOGGLE:
        return [Platform.BUTTON, Platform.BINARY_SENSOR]
    return [Platform.SWITCH]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up one Automation Trigger item."""
    data = AutomationTriggerData(hass, entry)
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = data
    await hass.config_entries.async_forward_entry_setups(entry, _platforms(entry))
    entry.async_on_unload(entry.add_update_listener(_async_update_options))
    return True


async def _async_update_options(hass: HomeAssistant, entry: ConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload one Automation Trigger item."""
    unload_ok = await hass.config_entries.async_forward_entry_unloads(
        entry, _platforms(entry)
    )
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id, None)
    return unload_ok
