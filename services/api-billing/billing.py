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
        if not line.strip():
            continue
        d = json.loads(line)
        if d["cliente"] == cliente and d["estado"] == "PENDIENTE_PAGO":
            total += d["monto_mxn"]
    return round(total, 2)
