import sys, pathlib, subprocess, time
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "packages" / "sdk-python"))
from kronos_sdk import KronosClient
def test_revoke():
    proc = subprocess.Popen([sys.executable, "services/api-gateway/api.py"], cwd=str(pathlib.Path(__file__).parent.parent))
    time.sleep(1)
    try:
        c = KronosClient("http://127.0.0.1:8001")
        r = c.verify("KRMV-MD33-001")
        assert r["estado"] == "VERIFIED", r
        print("✅ revoke test - 001 sigue VERIFIED")
        r2 = c.revoke("KRMV-MD33-NO-EXISTE")
        assert r2["estado"] == "INVALID", r2
        print("✅ revoke test - Revoke no existe = INVALID fail-closed")
        r3 = c.verify("KRMV-MD33-001")
        assert r3["estado"] == "VERIFIED", r3
        print("✅ revoke test - 001 sigue VERIFIED despues de prueba - No se toco")
        print("✅ 1 passed - Test revoke")
    finally:
        proc.terminate(); proc.wait()
if __name__ == "__main__":
    test_revoke()
