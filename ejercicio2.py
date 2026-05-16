from decimal import Decimal

total = Decimal("0")

while True:
    try:
        precio = Decimal(input("Ingrese un número u oprime '0' para terminar: "))
        if precio == 0:
            break
        total += precio

    except ValueError:
        print("Error: Por favor, ingrese un número o '0' para terminar.")
    except KeyboardInterrupt:
        print("\nPrograma interrumpido por el usuario.")
print(f"El total acumulado es: ${total}")