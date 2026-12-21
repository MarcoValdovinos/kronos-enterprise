import json, urllib.request, urllib.error
class KronosClient:
    def __init__(self, base="http://127.0.0.1:8001"):
        self.base = base.rstrip("/")
    def _req(self, metodo, ruta, datos=None):
        url = self.base + ruta
        body = json.dumps(datos).encode() if datos else None
        req = urllib.request.Request(url, data=body, method=metodo, headers={"Content-Type":"application/json"})
        try:
            with urllib.request.urlopen(req) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return json.loads(e.read().decode())
    def health(self):
        return self._req("GET", "/health")
    def emit(self, folio, contenido):
        return self._req("POST", "/emit", {"folio": folio, "contenido": contenido})
    def verify(self, folio):
        return self._req("GET", f"/verify/{folio}")

# Revoke - Se agrega sin tocar lo anterior
def _revoke(self, folio, motivo="Revocado"):
    return self._req("POST", "/revoke", {"folio": folio, "motivo": motivo})
KronosClient.revoke = _revoke
