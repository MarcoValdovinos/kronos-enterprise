# KRMV-MD33 - FASE 3 - Tiempo verificable
# RFC 3161: TSA firma hash + tiempo, TSA nunca ve documento, solo hash
# OTS Bitcoin: ancla hash en Bitcoin, nadie puede cambiar fecha
# [REAL] TSA Local con Ed25519 - [PENDIENTE] OTS Bitcoin real con `ots stamp`
import hashlib, json, time, datetime, pathlib
try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
    from cryptography.hazmat.primitives import serialization
    HAS_CRYPTO = True
except ImportError:
    HAS_CRYPTO = False
def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()
def sellar_tiempo(hash_hex: str, tsa_priv=None):
    ts = int(time.time())
    utc = datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).isoformat()
    payload = f"{hash_hex}|{ts}|KRMV-MD33-TSA".encode()
    firma = tsa_priv.sign(payload).hex() if tsa_priv else ""
    return {"hash": hash_hex, "timestamp": ts, "utc": utc, "tsa": "KRMV-MD33-TSA-LOCAL", "rfc3161": "TSP - TSA firma hash+tiempo, no ve documento", "ots": "[PENDIENTE] ots stamp archivo.ots", "firma_tsa": firma, "payload": payload.decode()}
def verificar_sello(sello: dict, hash_actual: str, tsa_pub_hex: str) -> dict:
    if sello["hash"] != hash_actual:
        return {"estado": "INVALID", "motivo": "Hash cambio - archivo modificado despues del sello"}
    if not HAS_CRYPTO or not sello.get("firma_tsa"):
        return {"estado": "INVALID", "motivo": "Sin firma TSA"}
    try:
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(tsa_pub_hex)).verify(bytes.fromhex(sello["firma_tsa"]), sello["payload"].encode())
        return {"estado": "VERIFIED", "utc": sello["utc"], "nota": "Documento existia en esa fecha con ese hash"}
    except Exception as e:
        return {"estado": "INVALID", "motivo": f"Firma TSA no verifica: {e}"}
if __name__ == "__main__":
    # Demo con tu propio krmv_md33.py
    p = pathlib.Path(__file__).parent / "krmv_md33.py"
    h = sha256_file(p)
    print(f"SHA-256 de krmv_md33.py: {h}")
    if HAS_CRYPTO:
        tsa_priv = Ed25519PrivateKey.generate()
        tsa_pub = tsa_priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
        sello = sellar_tiempo(h, tsa_priv)
        print(json.dumps(sello, indent=2))
        print(json.dumps(verificar_sello(sello, h, tsa_pub), indent=2))
        print(json.dumps(verificar_sello(sello, "0"*64, tsa_pub), indent=2))
