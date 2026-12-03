print("==================================")
print("Mi primera calculadora condicional")
print("==================================")

while True:
    print("")
    print("¿cual de las 6 operaciones quieres hacer?")
    print("1.sumar")
    print("2.restar")
    print("3.multiplicar")
    print("4.division")
    print("5.potencia")
    print("6.radiacion")
    print("7.salir y no hacer nada crack")
    print("---------------------------")

    opcion = input("Elige una opción:")

    if opcion == "1":
        num1 = input("Ingresa tu primer número favorito: ")
        num1 = int(num1)
        num2 = input("Ingresa tu segundo numero favorito: ")
        num2 = int(num2)
        print("El resultado de tu suma es:",num1+num2)

    elif opcion == "2":
        num1 = input("Ingresa tu tercer número favorito: ")
        num1 = int(num1)
        num2 = input("Ingresa tu cuarto número favorito: ")
        num2 = int(num2)
        print("El resultado de tu resta es:",num1-num2)

    elif opcion == "3":
        num1 = input("Ingresa tu quinto número favorito: ")
        num1 = int(num1)
        num2 = input("INgresa tu sexto número favorito: ")
        num2 = int(num2)
        print("El resulta de tu multiplicación es:",num1*num2)

    elif opcion == "4":
        num1 = input("Ingresa tu septimo número favorito: ")
        num1 = int(num1)
        num2 = input("Ingresa tu octavo número favorito: ")
        num2 = int(num2)
        print("El resultado de tu división es:",num1/num2)

    elif opcion == "5":
        num1 = input("Ingresa tu noveno número favorito: ")
        num1 = int(num1)
        num2 = input("Ingresa tu decimo número favorito: ")
        num2 = int(num2)
        print("El resultado de tu potencia es:",num1**num2)

    elif opcion == "6":
        num1 = input("Ingresa tu onceavo número favorito: ")
        num1 = int(num1)
        num2 = input("Ingresa tu doceavo número favorito: ")
        num2 = int(num2)
        print("El resultado de tu radicación es:",num1**(1/num2))

    elif opcion == "7":
        print("¡Muchas gracias por usar mi primera calculadora condicional!")
        break 

    else:
        print("opcion incorrecta. Intenta nuevamente crack")



print("=====================================================")
print("               ¡Que te vaya bien chau!               ")
print("=====================================================")