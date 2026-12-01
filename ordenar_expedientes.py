# Función para ordenar expedientes por código
def ordenar_expedientes_por_codigo(codigos, apo_pat, apo_mat, apo_nom, apo_dni, apo_telf, 
                                 est_pat, est_mat, est_nom, niveles, asuntos, estados):
    cantidad = len(codigos)

    for i in range(cantidad - 1):
        for j in range(cantidad - 1 - i):

            if codigos[j] > codigos[j + 1]:

                auxiliar = codigos[j]
                codigos[j] = codigos[j + 1]
                codigos[j + 1] = auxiliar

                auxiliar = apo_pat[j]
                apo_pat[j] = apo_pat[j + 1]
                apo_pat[j + 1] = auxiliar

                auxiliar = apo_mat[j]
                apo_mat[j] = apo_mat[j + 1]
                apo_mat[j + 1] = auxiliar

                auxiliar = apo_nom[j]
                apo_nom[j] = apo_nom[j + 1]
                apo_nom[j + 1] = auxiliar

                auxiliar = apo_dni[j]
                apo_dni[j] = apo_dni[j + 1]
                apo_dni[j + 1] = auxiliar

                auxiliar = apo_telf[j]
                apo_telf[j] = apo_telf[j + 1]
                apo_telf[j + 1] = auxiliar

                auxiliar = est_pat[j]
                est_pat[j] = est_pat[j + 1]
                est_pat[j + 1] = auxiliar

                auxiliar = est_mat[j]
                est_mat[j] = est_mat[j + 1]
                est_mat[j + 1] = auxiliar

                auxiliar = est_nom[j]
                est_nom[j] = est_nom[j + 1]
                est_nom[j + 1] = auxiliar

                auxiliar = niveles[j]
                niveles[j] = niveles[j + 1]
                niveles[j + 1] = auxiliar

                auxiliar = asuntos[j]
                asuntos[j] = asuntos[j + 1]
                asuntos[j + 1] = auxiliar

                auxiliar = estados[j]
                estados[j] = estados[j + 1]
                estados[j + 1] = auxiliar

    print("Expedientes ordenados correctamente.")