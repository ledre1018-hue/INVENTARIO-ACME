import json
from rutas import RUTA, BODEGAS, guardar_datos

def cargar_datos():
    try:
        with open(RUTA, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {"productos": {}, "inventario": {}, "historial": []}

def registrar_producto(datos):
    nombre = input("Nombre del producto: ").strip()
    proveedor = input("Proveedor: ").strip()
    nuevo_cod = str(len(datos["productos"]) + 1)
    datos["productos"][nuevo_cod] = {"nombre": nombre, "proveedor": proveedor}
    datos["inventario"][nuevo_cod] = {b: 0 for b in BODEGAS}
    guardar_datos(datos)
    print(f"Producto registrado. Codigo: {nuevo_cod}")

def ingresar_stock(datos):
    cod = input("Codigo del producto: ").strip()
    if cod not in datos["productos"]:
        print("Producto no encontrado.")
        return
    try:
        cantidad = int(input("Cantidad a ingresar: "))
        bodega = input(f"Bodega ({', '.join(BODEGAS)}): ").lower().strip()
        if bodega not in BODEGAS:
            print("Bodega no valida.")
            return
        descripcion = input("Descripcion: ").strip()
        datos["inventario"][cod][bodega] += cantidad
        datos["historial"].append({
            "cod_producto": cod, "bodega": bodega, "tipo": "Entrada",
            "cantidad": cantidad, "descripcion": descripcion
        })
        guardar_datos(datos)
        print("Stock actualizado.")
    except ValueError:
        print("Error: Cantidad invalida.")

def sacar_stock(datos):
    cod = input("Codigo del producto: ").strip()
    if cod not in datos["productos"]:
        print("Producto no encontrado.")
        return
    try:
        bodega = input(f"Bodega ({', '.join(BODEGAS)}): ").lower().strip()
        if bodega not in BODEGAS:
            print("Bodega no valida.")
            return
        cantidad = int(input("Cantidad a retirar: "))
        descripcion = input("Descripcion: ").strip()
        if datos["inventario"][cod][bodega] < cantidad:
            print(f"Stock insuficiente. Disponible: {datos['inventario'][cod][bodega]}")
            return
        datos["inventario"][cod][bodega] -= cantidad
        datos["historial"].append({
            "cod_producto": cod, "bodega": bodega, "tipo": "Salida",
            "cantidad": cantidad, "descripcion": descripcion
        })
        guardar_datos(datos)
        print("Retiro realizado.")
    except ValueError:
        print("Error: Cantidad invalida.")

def buscar_producto(datos):
    cod = input("Codigo del producto: ").strip()
    if cod in datos["productos"]:
        prod = datos["productos"][cod]
        inv = datos["inventario"][cod]
        print(f"\nDatos del Producto {cod}:")
        print(f"Nombre: {prod['nombre']}")
        print(f"Proveedor: {prod['proveedor']}")
        print("Stock por bodega:")
        for b in BODEGAS:
            print(f" - {b.capitalize()}: {inv[b]} unidades")
    else:
        print("Producto no encontrado.")

def historial_producto(datos):
    cod = input("Codigo del producto: ").strip()
    bodega = input(f"Bodega ({', '.join(BODEGAS)}): ").lower().strip()
    if bodega not in BODEGAS:
        print("Bodega no valida.")
        return
    print(f"\nMovimientos para {cod} en {bodega}:")
    movs = [m for m in datos["historial"] if m["cod_producto"] == cod and m["bodega"] == bodega]
    if movs:
        for m in movs:
            print(f"  Tipo: {m['tipo']} | Cantidad: {m['cantidad']} | {m['descripcion']}")
    else:
        print("No se encontraron movimientos.")

def mostrar_reporte(datos):
    print("\n--- Reporte General ---")
    print("Producto | Norte | Centro | Oriente | Total")
    total_global = 0
    for cod, inv in datos["inventario"].items():
        nombre = datos["productos"][cod]["nombre"]
        n = inv.get("norte", 0)
        c = inv.get("centro", 0)
        o = inv.get("oriente", 0)
        total = n + c + o
        total_global += total
        print(f"{nombre} | {n} | {c} | {o} | {total}")
    print(f"TOTAL GLOBAL: {total_global}")
    if input("\nGuardar reporte en archivo? (s/n): ").lower() == "s":
        with open("reporte_inventario.txt", "w") as f:
            f.write("Reporte de Inventario\n\n")
            for cod, inv in datos["inventario"].items():
                nombre = datos["productos"][cod]["nombre"]
                n = inv.get("norte", 0)
                c = inv.get("centro", 0)
                o = inv.get("oriente", 0)
                f.write(f"{nombre}: Norte({n}) - Centro({c}) - Oriente({o}) - Total({n+c+o})\n")
        print("Reporte guardado.")