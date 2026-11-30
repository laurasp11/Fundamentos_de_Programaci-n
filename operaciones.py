import datos
from datos import (
    codigos_exp, dnis, apellidos, nombres,
    bimestre1, bimestre2, bimestre3, promedios_finales, estados,
)
from validaciones import leer_nota_valida
from calculos import calcular_promedio


def ordenar_registros():
    total = datos.total_registros

    if total < 2:
        print("Se necesitan al menos 2 registros para ordenar.")
        return

    listas = [
        codigos_exp, dnis, apellidos, nombres,
        bimestre1, bimestre2, bimestre3,
        promedios_finales, estados,
    ]

    # burbuja, de mayor a menor promedio
    # al intercambiar hay que mover todas las listas para no mezclar datos
    for i in range(total - 1):
        for j in range(total - 1 - i):
            if promedios_finales[j] < promedios_finales[j + 1]:
                for lista in listas:
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]

    print("Registros ordenados por promedio (mayor a menor).")


def actualizar_calificaciones():
    if datos.total_registros == 0:
        print("No hay registros en el sistema.")
        return

    codigo = input("Ingrese el codigo de expediente (Ej. EXP-1001): ").strip().upper()

    for i in range(datos.total_registros):
        if codigos_exp[i].upper() == codigo:
            print(f"Estudiante: {apellidos[i]}, {nombres[i]}")
            print(
                f"Notas actuales: I={bimestre1[i]:.2f}, "
                f"II={bimestre2[i]:.2f}, III={bimestre3[i]:.2f}"
            )

            print("\nIngrese las nuevas notas:")
            bimestre1[i] = leer_nota_valida("Nuevo I Bimestre: ")
            bimestre2[i] = leer_nota_valida("Nuevo II Bimestre: ")
            bimestre3[i] = leer_nota_valida("Nuevo III Bimestre: ")

            calcular_promedio(i)

            print(
                f"Notas actualizadas. Promedio final: "
                f"{promedios_finales[i]:.2f} | Estado: {estados[i]}"
            )
            return

    print(f"Error: no existe un expediente con el codigo {codigo}.")