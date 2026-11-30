from datos import bimestre1, bimestre2, bimestre3, promedios_finales, estados


def calcular_promedio(i):
    suma = bimestre1[i] + bimestre2[i] + bimestre3[i]
    promedios_finales[i] = round(suma / 3, 2)

    if promedios_finales[i] >= 11:
        estados[i] = "APROBADO"
    else:
        estados[i] = "DESAPROBADO"