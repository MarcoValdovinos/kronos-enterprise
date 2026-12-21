import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "packages" / "core-kronos"))
from krmv_md33 import verificar_md33, MD33
from assembly import linea_ensamble
def test_md33_total_33():
    assert sum(len(v) for v in MD33.values()) == 33
    print("✅ test_md33_total_33: 33 puntos")
def test_md33_todo_ok_verified():
    checks = {k: True for g in MD33.values() for k in g}
    r = verificar_md33(checks)
    assert r["estado"] == "VERIFIED"
    print("✅ test_md33_todo_ok_verified: VERIFIED")
def test_md33_un_fallo_invalid():
    checks = {k: True for g in MD33.values() for k in g}
    checks["qr_cifrado"] = False
    r = verificar_md33(checks)
    assert r["estado"] == "INVALID"
    print("✅ test_md33_un_fallo_invalid: fail-closed")
def test_linea_ensamble():
    cadena = linea_ensamble()
    assert len(cadena) == 5
    for i in range(1,5):
        assert cadena[i]["hash_prev"] == cadena[i-1]["hash"]
    print("✅ test_linea_ensamble: 5 eslabones")
if __name__ == "__main__":
    test_md33_total_33(); test_md33_todo_ok_verified(); test_md33_un_fallo_invalid(); test_linea_ensamble()
    print("✅ 4 passed - KRMV-MD33")
