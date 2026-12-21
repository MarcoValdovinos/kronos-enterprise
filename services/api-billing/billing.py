# KRONOS ENTERPRISE v5.0 - PASO 12 - Billing - Sin docs, solo codigo
# Corre: python3 services/api-billing/billing.py
# Precios de tu check v5.0: Emision 2.00, Verificacion 0.50, Revocacion 2.00
import json, pathlib, time
LOG = pathlib.Path(__file__).parent / "invoices.jsonl"
PRECIOS = {"emit": 2.00, "verify": 0.50, "revoke": 2.00}
PLANES = {"starter": {"precio": 5000, "folios": 1000}, "enterprise": {"precio": 25000, "folios": 10000}}
def cobrar(cliente, accion, folio):
    monto = PRECIOS.get(accion, 0)
    factura = {"cliente": cliente, "accion": accion, "folio": folio, "monto_mxn": monto, "estado": "PENDIENTE_PAGO", "ts": int(time.time())}
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(factura, ensure_ascii=False) + "\n")
    return factura
def total_pendiente(cliente):
    if not LOG.exists():
        return 0
    total = 0
    for line in open(LOG, encoding="utf-8"):
        d = json.loads(line)
        if d["cliente"] == cliente and d["estado"] == "PENDIENTE_PAGO":
            total += d["monto_mxn"]
    return round(total, 2)
if __name__ == "__main__":
    print(cobrar("DEMO-MEZCAL", "emit", "KRMV-MD33-DEMO-006"))
    print(cobrar("DEMO-MEZCAL", "verify", "KRMV-MD33-DEMO-006"))
    print(cobrar("DEMO-MEZCAL", "verify", "KRMV-MD33-DEMO-002"))
    print(f"Total pendiente DEMO-MEZCAL: {total_pendiente('DEMO-MEZCAL')} MXN")
    print(f"Planes: {PLANES}")
