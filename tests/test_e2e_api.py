import sys, pathlib, subprocess, time
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "packages" / "sdk-python"))
from kronos_sdk import KronosClient
def test_e2e():
    proc = subprocess.Popen([sys.executable, "services/api-gateway/api.py"], cwd=str(pathlib.Path(__file__).parent.parent))
    time.sleep(1)
    try:
        c = KronosClient("http://127.0.0.1:8001")
        assert c.health()["estado"] == "OK"
        print("✅ e2e health OK")
        folio = f"KRMV-MD33-TEMP-{int(time.time())}"
        r = c.emit(folio, "Test e2e temporal - Se borra")
        assert r["estado"] == "VERIFIED", r
        print(f"✅ e2e emit {folio} VERIFIED")
        r2 = c.verify(folio)
        assert r2["estado"] == "VERIFIED"
        print("✅ e2e verify VERIFIED")
        r3 = c.verify("KRMV-MD33-NO-EXISTE-E2E")
        assert r3["estado"] == "INVALID"
        print("✅ e2e verify no existe INVALID fail-closed")
        r4 = c.revoke(folio, "Test terminado - Limpieza")
        assert r4["estado"] == "REVOKED", r4
        print(f"✅ e2e revoke {folio} REVOKED - Limpieza sin demo")
        import sqlite3
        con = sqlite3.connect(str(pathlib.Path(__file__).parent.parent / "folios.db"))
        con.execute("DELETE FROM folios_enterprise WHERE folio=?", (folio,))
        con.commit(); con.close()
        print("✅ e2e limpieza - Folio temporal borrado - Sin demo")
        print("✅ 1 passed - Test e2e API")
    finally:
        proc.terminate(); proc.wait()
if __name__ == "__main__":
    test_e2e()
