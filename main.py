import datos
from consultas import buscar_registro, listar_registros
from operaciones import ordenar_registros, actualizar_calificaciones
from archivo import guardar_en_archivo


def mostrar_menu():
    print("\n==============================================")
    print("     SISTEMA DE REGISTRO DE CALIFICACIONES")
    print("==============================================")
    print("1. Buscar registro por codigo o DNI")
    print("2. Ordenar registros por promedio final")
    print("3. Actualizar calificaciones")
    print("4. Listar todos los registros")
    print("5. Guardar y salir")


def main():
    opcion = 0

    while opcion != 5:
        mostrar_menu()

        try:
            opcion = int(input("\nSeleccione una opcion (1-5): "))
        except ValueError:
            print("Opcion no valida. Ingrese un numero del 1 al 5.")
            continue

        if opcion == 1:
            buscar_registro()
        elif opcion == 2:
            ordenar_registros()
        elif opcion == 3:
            actualizar_calificaciones()
        elif opcion == 4:
            listar_registros()
        elif opcion == 5:
            guardar_en_archivo(datos.total_registros)
            print("Saliendo del sistema. Hasta luego!")
        else:
            print("Opcion no valida. Intente de nuevo.")


if __name__ == "__main__":
    main()
