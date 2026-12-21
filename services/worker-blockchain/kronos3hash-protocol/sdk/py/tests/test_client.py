import re
def es_hash_valido(h):
    return bool(re.match(r"^0x[0-9a-fA-F]{64}$", h))
def test_hash_valido():
    assert es_hash_valido("0x" + "00" * 32) is True
    assert es_hash_valido("0x" + "ab" * 32) is True
    print("✅ py test hash valido OK")
def test_hash_invalido_fail_closed():
    assert es_hash_valido("") is False
    assert es_hash_valido("123") is False
    assert es_hash_valido("0x123") is False
    assert es_hash_valido("0x" + "zz" * 32) is False
    assert es_hash_valido("00" * 32) is False
    print("✅ py test hash invalido INVALID fail-closed")
if __name__ == "__main__":
    test_hash_valido()
    test_hash_invalido_fail_closed()
    print("✅ 2 passed - Test SDK PY")
