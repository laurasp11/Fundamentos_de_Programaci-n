# Función para buscar un expediente por código
def buscar_expediente_por_codigo(codigos, apo_pat, apo_mat, apo_nom,
                                 apo_dni, apo_telf, est_pat, est_mat,
                                 est_nom, niveles, asuntos, estados,
                                 codigo_buscar):
    encontrado = False

    for i in range(len(codigos)):
        if codigos[i] == codigo_buscar:

            print("EXPEDIENTE ENCONTRADO")
            print("Codigo:", codigos[i])
            print("Apoderado:", apo_pat[i], apo_mat[i], apo_nom[i])
            print("DNI:", apo_dni[i])
            print("Telefono:", apo_telf[i])
            print("Estudiante:", est_pat[i], est_mat[i], est_nom[i])
            print("Nivel:", niveles[i])
            print("Asunto:", asuntos[i])
            print("Estado:", estados[i])

            encontrado = True

    if not encontrado:
        print("No se encontro el expediente.")