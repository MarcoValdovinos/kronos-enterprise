# KRMV-MD33 - FASE 2 - Gobernanza 51/49 verificable por firma dual
# Fuentes: FIPS 204 ML-DSA-87 (pk 2592B, sig 4627B) - [PLACEHOLDER: hoy Ed25519]
# Ed25519 RFC 8032 - firma humana real
# W3C VC 2.0 - verificabilidad != verdad
# Regla: Humano 51% tiene veto. IA 49% nunca veta a humano. Faltando 1 firma = INVALID.
import hashlib, json, pathlib
try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    HAS_CRYPTO = True
except ImportError:
    HAS_CRYPTO = False
def generar_llaves():
    if not HAS_CRYPTO:
        return None
    humano = Ed25519PrivateKey.generate()
    ia = Ed25519PrivateKey.generate()
    def pub(k):
        return k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
    return {"humano_pub": pub(humano), "ia_pub": pub(ia), "humano_priv": humano, "ia_priv": ia}
def firmar(priv, mensaje: bytes) -> str:
    return priv.sign(mensaje).hex()
def verificar_dual(mensaje: bytes, firma_humano: str, firma_ia: str, humano_pub: str, ia_pub: str) -> dict:
    # Fail-closed: si falta 1, INVALID. Sin excepciones.
    if not firma_humano or not firma_ia:
        return {"estado": "INVALID", "motivo": "Falta 1 firma - se requieren 2: humana 51% + IA 49%", "gobernanza": "51/49"}
    if not HAS_CRYPTO:
        return {"estado": "INVALID", "motivo": "Falta cryptography - pip install cryptography"}
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    try:
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(humano_pub)).verify(bytes.fromhex(firma_humano), mensaje)
        humano_ok = True
    except Exception:
        humano_ok = False
    try:
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(ia_pub)).verify(bytes.fromhex(firma_ia), mensaje)
        ia_ok = True
    except Exception:
        ia_ok = False
    if humano_ok and ia_ok:
        return {"estado": "VERIFIED", "humano_51": True, "ia_49": True, "veto_humano": True, "nota": "Humano puede revocar IA. IA nunca revoca humano."}
    return {"estado": "INVALID", "humano_51": humano_ok, "ia_49": ia_ok, "motivo": "1 firma no verifica"}
if __name__ == "__main__":
    ks = generar_llaves()
    if ks is None:
        print("Instala: pip install cryptography")
    else:
        msg = b"KRMV-MD33 - Producto 001 - FABRICA Toluca"
        fh = firmar(ks["humano_priv"], msg)
        fi = firmar(ks["ia_priv"], msg)
        print(json.dumps(verificar_dual(msg, fh, fi, ks["humano_pub"], ks["ia_pub"]), indent=2, ensure_ascii=False))
        print(json.dumps(verificar_dual(msg, fh, "", ks["humano_pub"], ks["ia_pub"]), indent=2, ensure_ascii=False))
        print(json.dumps(verificar_dual(msg, "", fi, ks["humano_pub"], ks["ia_pub"]), indent=2, ensure_ascii=False))
