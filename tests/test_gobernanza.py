import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "packages" / "core-kronos"))
from gobernanza_51_49 import generar_llaves, firmar, verificar_dual
def test_dual_ok():
    ks = generar_llaves(); msg = b"test"
    r = verificar_dual(msg, firmar(ks["humano_priv"], msg), firmar(ks["ia_priv"], msg), ks["humano_pub"], ks["ia_pub"])
    assert r["estado"] == "VERIFIED"
    print("✅ test_dual_ok: 2 firmas = VERIFIED")
def test_falta_humano():
    ks = generar_llaves(); msg = b"test"
    r = verificar_dual(msg, "", firmar(ks["ia_priv"], msg), ks["humano_pub"], ks["ia_pub"])
    assert r["estado"] == "INVALID"
    print("✅ test_falta_humano_invalid: fail-closed")
def test_falta_ia():
    ks = generar_llaves(); msg = b"test"
    r = verificar_dual(msg, firmar(ks["humano_priv"], msg), "", ks["humano_pub"], ks["ia_pub"])
    assert r["estado"] == "INVALID"
    print("✅ test_falta_ia_invalid: fail-closed")
if __name__ == "__main__":
    test_dual_ok(); test_falta_humano(); test_falta_ia()
    print("✅ 3 passed - Gobernanza 51/49")
