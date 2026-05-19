print("===================================")
print("     BIENVENIDO A MEDIBOT ")
print("===================================")

nombre = input("Ingresa tu nombre: ")

while True:
    print("\nHola", nombre)
    print("¿Qué deseas hacer?")
    print("1. Agendar cita médica")
    print("2. Consultar resultados de exámenes")
    print("3. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        print("\nEspecialistas disponibles:")
        print("1. Medicina General")
        print("2. Cardiología")
        print("3. Dermatología")

        especialista = input("Selecciona el especialista: ")

        fecha = input("Ingresa la fecha deseada: ")

        if especialista == "1":
            print(f"\n Cita agendada en Medicina General para el {fecha}")
        elif especialista == "2":
            print(f"\n Cita agendada en Cardiología para el {fecha}")
        elif especialista == "3":
            print(f"\n Cita agendada en Dermatología para el {fecha}")
        else:
            print("\n Especialista no válido")

    elif opcion == "2":
        codigo = input("\nIngresa el código del examen: ")
        print(f"\n Resultado del examen {codigo}: Disponible")

    elif opcion == "3":
        print("\nGracias por usar MediBot ")
        break

    else:
        print("\n Opción inválida")






