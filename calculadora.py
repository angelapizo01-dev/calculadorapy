
print("🧮 Bienvenido a la calculadora básica")

while True:

    numero1 = float(input("\nIngresa el primer número: "))
    numero2 = float(input("Ingresa el segundo número: "))

    print("\nSelecciona una operación:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Ingresa el número de la operación (1-5): ")

    if opcion == "1":
        resultado = numero1 + numero2
        print("Resultado:", resultado)

    elif opcion == "2":
        resultado = numero1 - numero2
        print("Resultado:", resultado)

    elif opcion == "3":
        resultado = numero1 * numero2
        print("Resultado:", resultado)

    elif opcion == "4":
        if numero2 != 0:
            resultado = numero1 / numero2
            print("Resultado:", resultado)
        else:
            print("❌ No se puede dividir entre 0")

    elif opcion == "5":
        print("👋 Gracias por usar la calculadora")
        break

    else:
        print("❌ Opción no válida")