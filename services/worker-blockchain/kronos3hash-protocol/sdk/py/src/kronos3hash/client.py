import json
import urllib.request
from .types import RevokeResponse

class Kronos3HashClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def health(self):
        with urllib.request.urlopen(self.base_url + "/health") as r:
            return json.loads(r.read().decode())

    def revoke(self, folio_hash: str) -> RevokeResponse:
        data = json.dumps({"folioHash": folio_hash}).encode()
        req = urllib.request.Request(
            self.base_url + "/revoke",
            data=data,
            headers={"content-type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read().decode())
