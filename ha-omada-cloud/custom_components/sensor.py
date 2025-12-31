from homeassistant.components.sensor import SensorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    sensors = []

    for site_id, site in coordinator.data.items():
        sensors.append(
            OmadaSensor(
                coordinator,
                site["name"],
                "Clients",
                lambda d: d[site_id]["overview"]["clientNum"]
            )
        )

    async_add_entities(sensors)


class OmadaSensor(SensorEntity):
    def __init__(self, coordinator, site, name, value_fn):
        self.coordinator = coordinator
        self.site = site
        self.value_fn = value_fn
        self._attr_name = f"Omada {site} {name}"

    @property
    def native_value(self):
        return self.value_fn(self.coordinator.data)

    async def async_update(self):
        await self.coordinator.async_request_refresh()
