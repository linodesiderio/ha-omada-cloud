import requests

class OmadaCloudAPI:
    def __init__(self, email, password):
        self.email = email
        self.password = password
        self.session = requests.Session()
        self.token = None

    def login(self):
        r = self.session.post(
            "https://eu.tplinkcloud.com/login",
            json={
                "cloudUserName": self.email,
                "cloudPassword": self.password
            },
            timeout=10
        )
        r.raise_for_status()
        self.token = r.json()["result"]["token"]

    def headers(self):
        return {"X-Cloud-Token": self.token}

    def get(self, url):
        r = self.session.get(url, headers=self.headers(), timeout=10)
        if r.status_code == 401:
            self.login()
            r = self.session.get(url, headers=self.headers(), timeout=10)
        r.raise_for_status()
        return r.json()["result"]

    def sites(self):
        return self.get(f"{BASE_URL}/sites")["data"]

    def overview(self, site_id):
        return self.get(f"{BASE_URL}/sites/{site_id}/overview")
