lecturas = []

for i in range(5):
    temperatura = int (input(f"Ingrese la temperatura #{i+1}: "))
    lecturas.append(temperatura)

for temperatura in lecturas:
   match temperatura:
       
       case 0:
              print("ALERTA:  PUNTO DE CONGELACIÓN")
       case 100:
              print("ALERTA:  PUNTO DE EBULLICIÓN")
       case _:
              estado = "Estado: Estable" if 0 <= temperatura <= 50 else "Estado: Crítico" 
              print(estado)