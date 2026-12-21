# KRMV-MD33 - [REAL] Triple Ancla V2 + MD33
# Fuentes:
# - FIPS 203 ML-KEM-1024: pk 1568B, ct 1568B, Cat 5
# - FIPS 204 ML-DSA-87: pk 2592B, sig 4627B, sk 4896B, Cat 5
# - RFC 3161: TSP, TSA firma hash + tiempo, no ve documento
# - W3C VC 2.0: 15 May 2025, verificabilidad != verdad
# - ISO 22383:2020: reemplaza ISO 12931:2012 retirada, overt/covert/forensic
# - NOM-151-SCFI-2016: DOF 30 Mar 2017, constancia solo PSC acreditado
# - [COMPATIBLE CON NOM-151] no [CUMPLE NOM-151]
import hashlib, json, pathlib
def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()
MD33 = {
  "overt": ["sello_fisico","gradiente","holograma","serie","qr","color","textura","tamano","peso","empaque","etiqueta"],
  "covert": ["microtexto","tinta_uv","qr_cifrado","nfc","gradiente_luz","firma_ed25519","firma_ml_dsa_87","huella_sha256","sello_rfc3161","ots_bitcoin","cadena_logistica"],
  "forense": ["analisis_tinta","analisis_papel","analisis_chip","verif_llave","verif_revocacion","verif_cadena","verif_gps","verif_temp","verif_tiempo","veto_humano_51","firma_ia_49"],
}
def verificar_md33(checks: dict) -> dict:
    faltantes = [k for grupo in MD33.values() for k in grupo if not checks.get(k, False)]
    total = sum(len(v) for v in MD33.values())
    pasados = total - len(faltantes)
    return {
        "producto": "KRMV-MD33",
        "total_puntos": total,
        "pasados": pasados,
        "faltantes": faltantes,
        "estado": "VERIFIED" if len(faltantes) == 0 else "INVALID",
        "nota": "Verificabilidad != verdad. Verifica que no cambio, no que contenido sea verdad. W3C VC 2.0",
        "estandar": "ISO 22383:2020, FIPS 203/204, RFC 3161, W3C VC 2.0, [COMPATIBLE CON NOM-151]",
    }
if __name__ == "__main__":
    demo_ok = {k: True for grupo in MD33.values() for k in grupo}
    print(json.dumps(verificar_md33(demo_ok), indent=2, ensure_ascii=False))
    demo_fail = dict(demo_ok); demo_fail["qr_cifrado"] = False
    print(json.dumps(verificar_md33(demo_fail), indent=2, ensure_ascii=False))
