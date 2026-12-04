"""Config flow for the Automation Trigger integration."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers.selector import (
    EntitySelector,
    EntitySelectorConfig,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
)

from . import (
    CONF_NAME,
    CONF_OFF_AUTOMATION,
    CONF_ON_AUTOMATION,
    CONF_TYPE,
    DOMAIN,
    TYPE_SWITCH,
    TYPE_TOGGLE,
)

_DATA_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_NAME): TextSelector(),
        vol.Required(CONF_TYPE, default=TYPE_SWITCH): SelectSelector(
            SelectSelectorConfig(
                options=[
                    {"value": TYPE_SWITCH, "label": "On/Off switch"},
                    {"value": TYPE_TOGGLE, "label": "Toggle"},
                ],
                mode=SelectSelectorMode.DROPDOWN,
            )
        ),
        vol.Optional(CONF_ON_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
        vol.Optional(CONF_OFF_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
    }
)

_OPTIONS_SCHEMA = vol.Schema(
    {
        vol.Optional(CONF_ON_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
        vol.Optional(CONF_OFF_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
    }
)


def _validate_automations(
    user_input: dict[str, Any],
) -> str | None:
    """Return an error key, or None if the automation choice is usable."""
    on_auto = user_input.get(CONF_ON_AUTOMATION)
    off_auto = user_input.get(CONF_OFF_AUTOMATION)
    if not on_auto and not off_auto:
        return "no_automation"
    if on_auto and on_auto == off_auto:
        return "same_automation"
    return None


class AutomationTriggerConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle adding a new Automation Trigger item."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            name = (user_input.get(CONF_NAME) or "").strip()
            if not name:
                errors["name"] = "empty_name"
            else:
                user_input[CONF_NAME] = name
                for entry in self._async_current_entries():
                    if (entry.data.get(CONF_NAME, "").strip().lower()) == name.lower():
                        errors["name"] = "duplicate_name"
                        break
            if not errors:
                if error := _validate_automations(user_input):
                    errors["base"] = error
            if not errors:
                return self.async_create_entry(
                    title=user_input[CONF_NAME], data=user_input
                )
        return self.async_show_form(
            step_id="user", data_schema=_DATA_SCHEMA, errors=errors
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return AutomationTriggerOptionsFlow(config_entry)


class AutomationTriggerOptionsFlow(OptionsFlow):
    """Handle changing which automations an item triggers."""

    def __init__(self, config_entry) -> None:
        self.config_entry = config_entry

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            if error := _validate_automations(user_input):
                errors["base"] = error
            else:
                return self.async_create_entry(title="", data=user_input)
        schema = self.add_suggested_values_to_schema(
            _OPTIONS_SCHEMA,
            {
                CONF_ON_AUTOMATION: self.config_entry.options.get(
                    CONF_ON_AUTOMATION
                )
                or self.config_entry.data.get(CONF_ON_AUTOMATION),
                CONF_OFF_AUTOMATION: self.config_entry.options.get(
                    CONF_OFF_AUTOMATION
                )
                or self.config_entry.data.get(CONF_OFF_AUTOMATION),
            },
        )
        return self.async_show_form(step_id="init", data_schema=schema, errors=errors)
