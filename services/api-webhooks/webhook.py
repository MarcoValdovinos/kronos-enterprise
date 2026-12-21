# KRONOS ENTERPRISE v5.0 - PASO 11 - Webhooks - Sin docs, solo codigo
# Corre: python3 services/api-webhooks/webhook.py
# Escucha en http://127.0.0.1:8002/hook
# Guarda cada aviso en webhooks.log.jsonl - 1 linea = 1 aviso
import json, pathlib
from http.server import BaseHTTPRequestHandler, HTTPServer
LOG = pathlib.Path(__file__).parent / "webhooks.log.jsonl"
class H(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/hook":
            n = int(self.headers.get("Content-Length", 0))
            datos = json.loads(self.rfile.read(n).decode() or "{}")
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(json.dumps(datos, ensure_ascii=False) + "\n")
            print(f"WEBHOOK RECIBIDO: {datos.get('folio')} - {datos.get('estado')}")
            b = json.dumps({"estado": "OK", "recibido": datos.get("folio")}).encode()
            self.send_response(200); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers()
            self.wfile.write(b)
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, *a): pass
if __name__ == "__main__":
    print("KRONOS WEBHOOK en http://127.0.0.1:8002/hook - Esperando avisos")
    HTTPServer(("0.0.0.0", 8002), H).serve_forever()
