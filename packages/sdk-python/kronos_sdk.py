# KRONOS ENTERPRISE v5.0 - PASO 7 - SDK Python - kronos-sdk
# Uso: from kronos_sdk import KronosClient
# Cliente = KronosClient("http://127.0.0.1:8001")
# Cliente.emit("KRMV-MD33-DEMO-003", "Mezcal Lote 2")
# Cliente.verify("KRMV-MD33-DEMO-002")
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
if __name__ == "__main__":
    c = KronosClient()
    print(c.health())
    print(c.emit("KRMV-MD33-DEMO-003", "Mezcal Oaxaqueno Lote 2 - SDK"))
    print(c.verify("KRMV-MD33-DEMO-003"))
    print(c.verify("KRMV-MD33-NO-EXISTE"))
