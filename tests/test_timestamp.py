import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "packages" / "core-kronos"))
from timestamp_rfc3161 import sellar_tiempo, verificar_sello
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
def test_sello_ok():
    priv = Ed25519PrivateKey.generate()
    pub = priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
    s = sellar_tiempo("a"*64, priv)
    assert verificar_sello(s, "a"*64, pub)["estado"] == "VERIFIED"
    print("✅ test_sello_ok: VERIFIED")
def test_hash_cambiado():
    priv = Ed25519PrivateKey.generate()
    pub = priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
    s = sellar_tiempo("a"*64, priv)
    assert verificar_sello(s, "b"*64, pub)["estado"] == "INVALID"
    print("✅ test_hash_cambiado_invalid: fail-closed")
if __name__ == "__main__":
    test_sello_ok(); test_hash_cambiado()
    print("✅ 2 passed - Timestamp RFC 3161")
