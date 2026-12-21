# KRONOS ENTERPRISE - PASO 9 - Test e2e API + SDK - Sin servidor externo, prueba real
import sys, pathlib, subprocess, time, json, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "packages" / "sdk-python"))
from kronos_sdk import KronosClient
def test_e2e():
    proc = subprocess.Popen([sys.executable, "services/api-gateway/api.py"], cwd=str(pathlib.Path(__file__).parent.parent))
    time.sleep(1)
    try:
        c = KronosClient("http://127.0.0.1:8001")
        assert c.health()["estado"] == "OK"
        print("✅ e2e health OK")
        folio = f"KRMV-MD33-E2E-{int(time.time())}"
        r = c.emit(folio, "Test e2e")
        assert r["estado"] == "VERIFIED", r
        print(f"✅ e2e emit {folio} VERIFIED")
        r2 = c.verify(folio)
        assert r2["estado"] == "VERIFIED" and r2["folio"] == folio
        print("✅ e2e verify VERIFIED")
        r3 = c.verify("KRMV-MD33-NO-EXISTE-E2E")
        assert r3["estado"] == "INVALID"
        print("✅ e2e verify no existe INVALID fail-closed")
        print("✅ 1 passed - Test e2e API")
    finally:
        proc.terminate()
        proc.wait()
if __name__ == "__main__":
    test_e2e()
