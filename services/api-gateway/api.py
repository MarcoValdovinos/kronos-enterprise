import json, hashlib, sqlite3, pathlib, time
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
DB = pathlib.Path(__file__).parent.parent.parent / "folios.db"
def db():
    con = sqlite3.connect(str(DB))
    con.execute("CREATE TABLE IF NOT EXISTS folios_enterprise (id TEXT PRIMARY KEY, folio TEXT UNIQUE NOT NULL, sha256 TEXT NOT NULL, hash_prev TEXT NOT NULL, estacion TEXT NOT NULL, estado TEXT DEFAULT 'VERIFIED', created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
    return con
class H(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers()
        self.wfile.write(b)
    def do_POST(self):
        n = int(self.headers.get("Content-Length",0))
        datos = json.loads(self.rfile.read(n).decode() or "{}")
        if self.path == "/emit":
            folio = datos.get("folio")
            if not folio:
                self._json(400, {"estado":"INVALID","motivo":"Falta folio"}); return
            h = hashlib.sha256(datos.get("contenido", folio).encode()).hexdigest()
            con = db()
            try:
                con.execute("INSERT INTO folios_enterprise (id, folio, sha256, hash_prev, estacion) VALUES (?,?,?,?,?)", (folio, folio, h, "0"*64, "FABRICA"))
                con.commit()
                self._json(201, {"estado":"VERIFIED","folio":folio,"sha256":h})
            except Exception as e:
                self._json(400, {"estado":"INVALID","motivo":str(e)})
            con.close()
        elif self.path == "/revoke":
            folio = datos.get("folio")
            motivo = datos.get("motivo", "Revocado")
            con = db()
            cur = con.execute("UPDATE folios_enterprise SET estado='REVOKED' WHERE folio=?", (folio,))
            con.commit()
            con.close()
            if cur.rowcount == 0:
                self._json(404, {"estado":"INVALID","motivo":"Folio no existe"})
            else:
                self._json(200, {"estado":"REVOKED","folio":folio,"motivo":motivo})
        else:
            self._json(404, {"estado":"INVALID","motivo":"Ruta no existe"})
    def do_GET(self):
        if self.path.startswith("/verify/"):
            folio = urllib.parse.unquote(self.path.split("/verify/")[1])
            con = db()
            row = con.execute("SELECT folio, sha256, estacion, estado FROM folios_enterprise WHERE folio=?", (folio,)).fetchone()
            con.close()
            if row:
                self._json(200, {"estado":row[3],"folio":row[0],"sha256":row[1],"estacion":row[2]})
            else:
                self._json(404, {"estado":"INVALID","motivo":"Folio no existe"})
        elif self.path == "/health":
            self._json(200, {"estado":"OK","servicio":"KRONOS ENTERPRISE API"})
        else:
            self._json(404, {"estado":"INVALID","motivo":"Ruta no existe"})
    def log_message(self, *a): pass
if __name__ == "__main__":
    print("KRONOS API en http://127.0.0.1:8001 - POST /emit - POST /revoke - GET /verify/<folio>")
    HTTPServer(("0.0.0.0", 8001), H).serve_forever()
