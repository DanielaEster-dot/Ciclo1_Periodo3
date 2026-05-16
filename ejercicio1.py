codigo = input("Ingrese la etiqueta de rastreo: ")

if codigo == "" or codigo is None:
    print("Error: La etiqueta de rastreo no puede estar vacía.")
else:
    categoria = codigo[5:-3]
    print("La categoría de la etiqueta de rastreo es:", categoria)

    ruta = "Ruta Local" if categoria.endswith("SV") else "Ruta Internacional"
    print("La ruta de la etiqueta de rastreo es:", ruta)