import json

RUTA = "inventario.json"
BODEGAS = ["norte", "centro", "oriente"]

def guardar_datos(datos):
    with open(RUTA, "w") as archivo:
        json.dump(datos, archivo, indent=4)