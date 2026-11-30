def validar_solo_numeros(texto):
    return bool(texto) and texto.isdigit()


def validar_solo_letras(texto):
    texto = texto.strip()
    if not texto:
        return False

    permitidos = "abcdefghijklmnñopqrstuvwxyzáéíóúü "
    for c in texto:
        if c.lower() not in permitidos:
            return False
    return True


def leer_texto_valido(mensaje):
    while True:
        texto = input(mensaje).strip()
        if validar_solo_letras(texto):
            return texto
        print("Error: solo se permiten letras y espacios.")


def leer_nota_valida(mensaje):
    # la nota tiene que estar entre 0 y 20
    while True:
        try:
            entrada = input(mensaje).strip().replace(",", ".")
            nota = float(entrada)

            if nota >= 0 and nota <= 20:
                return nota

            print("Error: la nota debe estar entre 0 y 20.")
        except ValueError:
            print("Error: ingrese un numero valido.")