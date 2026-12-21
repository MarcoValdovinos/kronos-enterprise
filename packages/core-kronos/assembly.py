# KRMV-MD33 - Linea de ensamble: Fabrica -> Almacen -> Transporte -> Aduana -> Cliente
# Cada eslabon genera su propio hash encadenado
import hashlib, json, time
def eslabon(anterior_hash: str, estacion: str, gps: str, temp: str) -> dict:
    payload = f"{anterior_hash}|{estacion}|{gps}|{temp}|{int(time.time())}"
    h = hashlib.sha256(payload.encode()).hexdigest()
    return {"estacion": estacion, "gps": gps, "temp": temp, "hash_prev": anterior_hash, "hash": h, "timestamp": int(time.time())}
def linea_ensamble():
    cadena = []
    prev = "0"*64
    for estacion, gps, temp in [
        ("FABRICA", "19.2926,-99.6567", "20.0C"),
        ("ALMACEN", "19.2900,-99.6500", "19.8C"),
        ("TRANSPORTE", "19.5000,-99.2000", "18.5C"),
        ("ADUANA", "51.9244,4.4777", "-18.1C"),
        ("CLIENTE", "51.9244,4.4777", "-18.1C"),
    ]:
        e = eslabon(prev, estacion, gps, temp)
        cadena.append(e)
        prev = e["hash"]
    return cadena
if __name__ == "__main__":
    print(json.dumps(linea_ensamble(), indent=2))
