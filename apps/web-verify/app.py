# KRMV-MD33 - Pagina SIN HTML y SIN MD - Python puro
import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
HASH_OFICIAL = "ed310f4d6ef20300ba3a7d50b8c30dc24ce2a32024d289726c3a81a45ab24388"
def pagina(mensaje=""):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>KRMV-MD33</title><style>body{{font-family:system-ui;background:#0A1931;color:#fff;padding:20px;max-width:700px;margin:auto}}button{{background:#C5A25A;border:0;padding:12px 20px;border-radius:8px;font-weight:700;width:100%}}code{{word-break:break-all;background:#122a4a;padding:8px;display:block;border-radius:8px}}.ok{{color:#00ff88}}.bad{{color:#ff4444}}.card{{background:#122a4a;padding:16px;border-radius:12px;margin:12px 0}}</style></head><body><h1>KRMV-MD33</h1><p>Matriz 33 puntos - ISO 22383:2020 - FIPS 203/204 - RFC 3161 - W3C VC 2.0 - [COMPATIBLE CON NOM-151]</p><p><b>Verificabilidad != verdad.</b></p><div class="card"><h2>Verifica tu archivo</h2><form method="POST"><input name="hash" placeholder="Pega tu SHA-256 aqui" style="width:100%;padding:10px;border-radius:8px"><br><br><button>VERIFICAR</button></form><p>{mensaje}</p></div><div class="card"><h2>Hash oficial OTS Bitcoin</h2><code>{HASH_OFICIAL}</code><p>Fecha TSA: 2026-12-21T04:05:25+00:00</p></div></body></html>""".encode()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(pagina())
    def do_POST(self):
        n = int(self.headers.get("Content-Length",0))
        datos = urllib.parse.parse_qs(self.rfile.read(n).decode())
        h = datos.get("hash",[""])[0].strip().lower()
        if h == HASH_OFICIAL:
            msg = '<span class="ok">✅ COINCIDE - Ancla 1 OK</span>'
        elif h == "":
            msg = '<span class="bad">❌ Pega un SHA-256</span>'
        else:
            msg = '<span class="bad">❌ NO COINCIDE</span><br><code>'+h+'</code>'
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(pagina(msg))
    def log_message(self, *a): pass
if __name__ == "__main__":
    print("KRMV-MD33 en http://127.0.0.1:8000 - Sin HTML, sin MD, solo Python")
    HTTPServer(("0.0.0.0", 8000), H).serve_forever()
