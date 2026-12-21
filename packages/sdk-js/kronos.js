class KronosClient {
  constructor(base = "http://127.0.0.1:8001") { this.base = base.replace(/\/$/, ""); }
  async _req(metodo, ruta, datos = null) {
    const r = await fetch(this.base + ruta, {
      method: metodo,
      headers: { "Content-Type": "application/json" },
      body: datos ? JSON.stringify(datos) : null,
    });
    return await r.json();
  }
  health() { return this._req("GET", "/health"); }
  emit(folio, contenido) { return this._req("POST", "/emit", { folio, contenido }); }
  verify(folio) { return this._req("GET", "/verify/" + encodeURIComponent(folio)); }
}
module.exports = { KronosClient };
KronosClient.prototype.revoke = function(folio, motivo = "Revocado") { return this._req("POST", "/revoke", { folio, motivo }); };
