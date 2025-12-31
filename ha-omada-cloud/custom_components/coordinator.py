from datetime import timedelta
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from .const import UPDATE_INTERVAL

class OmadaCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, api):
        super().__init__(
            hass,
            logger=None,
            name="Omada Cloud",
            update_interval=timedelta(seconds=UPDATE_INTERVAL),
        )
        self.api = api

    async def _async_update_data(self):
        try:
            data = {}
            for site in self.api.sites():
                data[site["siteId"]] = {
                    "name": site["name"],
                    "overview": self.api.overview(site["siteId"])
                }
            return data
        except Exception as err:
            raise UpdateFailed(err)
