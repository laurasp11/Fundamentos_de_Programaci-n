def actualizar_calificaciones():
    if total_registros == 0:
        print("No hay registros en el sistema.")
        return

    codigo = input(
        "Ingrese el código de expediente (Ej. EXP-1001): "
    ).strip().upper()

    for i in range(total_registros):
        if codigos_exp[i].upper() == codigo:
            print(f"Estudiante: {apellidos[i]}, {nombres[i]}")
            print(
                f"Notas actuales: I={bimestre1[i]:.2f}, "
                f"II={bimestre2[i]:.2f}, "
                f"III={bimestre3[i]:.2f}"
            )

            print("\nIngrese las nuevas calificaciones:")
            bimestre1[i] = leer_nota_valida("Nuevo I Bimestre: ")
            bimestre2[i] = leer_nota_valida("Nuevo II Bimestre: ")
            bimestre3[i] = leer_nota_valida("Nuevo III Bimestre: ")

            calcular_promedio(i)

            print(
                f"Actualización exitosa. Promedio final: "
                f"{promedios_finales[i]:.2f} | Estado: {estados[i]}"
            )
            return

    print(f"Error: No existe un expediente con el código {codigo}.")