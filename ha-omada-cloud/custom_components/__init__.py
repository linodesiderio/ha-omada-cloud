from .api import OmadaCloudAPI
from .coordinator import OmadaCoordinator
from .const import DOMAIN

async def async_setup_entry(hass, entry):
    api = OmadaCloudAPI(
        entry.data["email"],
        entry.data["password"]
    )
    api.login()

    coordinator = OmadaCoordinator(hass, api)
    await coordinator.async_config_entry_first_refresh()

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator

    await hass.config_entries.async_forward_entry_setups(
        entry, ["sensor", "switch"]
    )
    return True
