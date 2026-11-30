import datos
from datos import (
    codigos_exp, dnis, apellidos, nombres,
    bimestre1, bimestre2, bimestre3, promedios_finales, estados,
)


def mostrar_registro(i):
    print("\n--------------------------------")
    print(f"Codigo de expediente: {codigos_exp[i]}")
    print(f"DNI: {dnis[i]}")
    print(f"Estudiante: {apellidos[i]}, {nombres[i]}")
    print(f"I Bimestre: {bimestre1[i]:.2f}")
    print(f"II Bimestre: {bimestre2[i]:.2f}")
    print(f"III Bimestre: {bimestre3[i]:.2f}")
    print(f"Promedio final: {promedios_finales[i]:.2f}")
    print(f"Estado: {estados[i]}")
    print("--------------------------------")


def buscar_registro():
    if datos.total_registros == 0:
        print("No hay registros en el sistema.")
        return

    busqueda = input("Ingrese el codigo (EXP-1001) o el DNI: ").strip().upper()
    encontrado = False

    for i in range(datos.total_registros):
        if codigos_exp[i].upper() == busqueda or dnis[i] == busqueda:
            mostrar_registro(i)
            encontrado = True

    if not encontrado:
        print(f"No se encontro ningun registro con: {busqueda}")


def listar_registros():
    if datos.total_registros == 0:
        print("No hay registros para mostrar.")
        return

    print("\n========== LISTADO GENERAL ==========")

    for i in range(datos.total_registros):
        print(
            f"{i + 1}. [{codigos_exp[i]}] DNI: {dnis[i]} | "
            f"{apellidos[i]}, {nombres[i]} | "
            f"I: {bimestre1[i]:.2f}, II: {bimestre2[i]:.2f}, "
            f"III: {bimestre3[i]:.2f} | "
            f"Promedio: {promedios_finales[i]:.2f} | {estados[i]}"
        )

    print("=====================================")