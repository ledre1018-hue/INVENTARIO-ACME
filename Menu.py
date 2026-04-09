import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from inventario import (
    cargar_datos,
    registrar_producto,
    ingresar_stock,
    sacar_stock,
    buscar_producto,
    historial_producto,
    mostrar_reporte
)

def main():
    datos = cargar_datos()
    print("\n=== INVENTARIO ACME ===")
    while True:
        print()
        print("- Menu -")
        print("1. Registrar producto")
        print("2. Ingresar productos")
        print("3. Sacar productos")
        print("4. Buscar producto")
        print("5. Historial")
        print("6. Reporte")
        print("0. Salir")
        try:
            opcion = int(input("Seleccion: "))
            match opcion:
                case 1: registrar_producto(datos)
                case 2: ingresar_stock(datos)
                case 3: sacar_stock(datos)
                case 4: buscar_producto(datos)
                case 5: historial_producto(datos)
                case 6: mostrar_reporte(datos)
                case 0:
                    print("Saliendo...")
                    break
                case _:
                    print("ERROR ---> Opcion invalida")
        except ValueError:
            print("ERROR ---> Solo numeros")

if __name__ == "__main__":
    main()