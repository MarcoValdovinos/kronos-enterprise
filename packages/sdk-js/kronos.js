// KRONOS ENTERPRISE v5.0 - PASO 10 - SDK JS - Sin docs, sin .txt, sin .md, sin .html
// Uso: const { KronosClient } = require('./kronos.js')
// const c = new KronosClient("http://127.0.0.1:8001")
// await c.emit("KRMV-MD33-DEMO-004", "Mezcal Lote 3")
// await c.verify("KRMV-MD33-DEMO-002")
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
if (require.main === module) {
  (async () => {
    const c = new KronosClient();
    console.log(await c.health());
    console.log(await c.emit("KRMV-MD33-DEMO-004", "Mezcal Oaxaqueno Lote 3 - SDK JS"));
    console.log(await c.verify("KRMV-MD33-DEMO-004"));
    console.log(await c.verify("KRMV-MD33-NO-EXISTE"));
  })();
}
