from homeassistant.components.switch import SwitchEntity

async def async_setup_entry(hass, entry, async_add_entities):
    api = hass.data["omada_api"]
    switches = []

    for site in api.get_sites():
        for ssid in api.ssids(site["siteId"]):
            switches.append(
                OmadaSSIDSwitch(
                    api,
                    site["siteId"],
                    ssid["id"],
                    f"{site['name']} {ssid['name']}",
                    ssid["enabled"]
                )
            )

    async_add_entities(switches)


class OmadaSSIDSwitch(SwitchEntity):
    def __init__(self, api, site_id, wlan_id, name, state):
        self.api = api
        self.site_id = site_id
        self.wlan_id = wlan_id
        self._attr_name = f"Omada SSID {name}"
        self._state = state

    @property
    def is_on(self):
        return self._state

    def turn_on(self, **kwargs):
        self.api.set_ssid(self.site_id, self.wlan_id, True)
        self._state = True

    def turn_off(self, **kwargs):
        self.api.set_ssid(self.site_id, self.wlan_id, False)
        self._state = False
