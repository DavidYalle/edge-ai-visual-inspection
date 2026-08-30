import json
import time

def generar_payload(coordenadas, caracteristicas):
    payload = {
        "timestamp": time.time(),
        "roi": coordenadas,
        "image_size": [224, 224],
        "features": caracteristicas,
        "status": "READY"
    }
    return payload

def imprimir_contrato(payload):
    print("\n[INFO] Transmitiendo JSON al subsistema Edge AI:")
    print(json.dumps(payload, indent=4))