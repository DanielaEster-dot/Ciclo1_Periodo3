
while True:
    faltas = 0

    total_de_dias = int(input("Cantidad de días: "))

    for _ in range(total_de_dias):
        asistencia = input("Ingresar asistencia (P=Presente, F=Falta): ").upper()

        if asistencia == "F":
            faltas += 1

        estado = "Asistencia perfecta" if faltas == 0 else "Asistencia regular" if faltas <= 3 else "Asistencia deficiente"

    print(f"Faltas: {faltas} ") 
    print(f"Estado: {estado}")

    respuesta = input("¿Terminar con el control de asistencia? (Si/No): ").strip().lower() 
        
    if respuesta == "si":
       break
    