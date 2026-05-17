import re
lista_estudiantes = []
bandera_salir = False
contador_estudiantes = 0

def validar_id():
    while True:
        id_estudiante = input("Ingrese el ID: ")
        if not id_estudiante.isdigit():
            print(" Solo se permiten números en el ID.")
            continue
        if any(est["id"] == id_estudiante for est in lista_estudiantes):
            print(" El ID ya existe. Ingrese uno diferente.")
            continue
        return id_estudiante
    

def validar_nombre(campo):
    while True:
        valor = input(f"Ingrese {campo}: ")
        if not re.match("^[A-Za-zÁÉÍÓÚáéíóúñÑ ]+$", valor):
            print(f" Solo se permiten letras en {campo}.")
            continue
        return valor

def validar_edad():
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            return edad
        except ValueError:
            print(" Ingrese una edad válida (solo números).")

def agregar_estudiante():
    global contador_estudiantes

    id_estudiante = validar_id()
    nombre = validar_nombre("el nombre")
    apellidos = validar_nombre("los apellidos")
    edad = validar_edad()

    estudiante = {
        "id": id_estudiante,
        "nombre": nombre,
        "apellidos": apellidos,
        "edad": edad
    }

    lista_estudiantes.append(estudiante)
    contador_estudiantes += 1

    print(" Estudiante agregado correctamente.")

def mostrar_estudiantes():
    if len(lista_estudiantes) == 0:
        print(" No hay estudiantes registrados.")
    else:
        print("\n LISTA COMPLETA DE ESTUDIANTES")
        print("===================")
        for i, estudiante in enumerate(lista_estudiantes, start=1):
            print(f"\nEstudiante {i}:")
            print(f"  ID: {estudiante['id']}")
            print(f"  Nombre: {estudiante['nombre']}")
            print(f"  Apellidos: {estudiante['apellidos']}")
            print(f"  Edad: {estudiante['edad']}")
        print("==================")

def buscar_estudiante():
    id_buscar = input(" Ingrese el ID a buscar: ")

    estudiante_encontrado = next((est for est in lista_estudiantes if est["id"] == id_buscar), None)

    if estudiante_encontrado:
        print("\n Estudiante encontrado")
        print(f"  ID: {estudiante_encontrado['id']}")
        print(f"  Nombre: {estudiante_encontrado['nombre']}")
        print(f"  Apellidos: {estudiante_encontrado['apellidos']}")
        print(f"  Edad: {estudiante_encontrado['edad']}")
    else:
        print(" Estudiante no encontrado.")

def eliminar_estudiante():
    id_eliminar = input("Ingrese el ID del estudiante a eliminar: ")

    estudiante_encontrado = next((est for est in lista_estudiantes if est["id"] == id_eliminar), None)

    if estudiante_encontrado:
        print("\n Estudiante encontrado para eliminar:")
        print(f"  ID: {estudiante_encontrado['id']}")
        print(f"  Nombre: {estudiante_encontrado['nombre']}")
        print(f"  Apellidos: {estudiante_encontrado['apellidos']}")
        print(f"  Edad: {estudiante_encontrado['edad']}")
        lista_estudiantes.remove(estudiante_encontrado)
        print(" Estudiante eliminado correctamente.")
    else:
        print(" Estudiante no encontrado.")

while not bandera_salir:
    print("\n SISTEMA DE GESTIÓN DE ESTUDIANTES")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Eliminar estudiante")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_estudiante()
    elif opcion == "2":
        mostrar_estudiantes()
    elif opcion == "3":
        buscar_estudiante()
    elif opcion == "4":
        eliminar_estudiante()
    elif opcion == "5":
        confirmar = input("¿Está seguro que desea salir? (si/no): ").strip().lower()
        if confirmar == "si":
            print(" Gracias por usar el sistema de gestion estudiantil.")
            bandera_salir = True

           
        elif confirmar == "no":
            print(" Regresando al menú principal...")
        else:
            print("Respuesta inválida. Regresando al menú principal...")
    else:
        print(" Opción inválida.")
