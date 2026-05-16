nombre_completo = input("Ingrese su nombre completo (Nombre y Apellido): ")

lista_nombres = nombre_completo.split()

lista_invertida = lista_nombres[::-1]
print("\n---Iniciando transformación de privacidad---\n")

for palabra in lista_invertida:
    letras_modificadas = []
    for letra in palabra:
        letras_modificadas.append(letra)
    palabra_formateada = ".".join(letras_modificadas)
    print(palabra_formateada)