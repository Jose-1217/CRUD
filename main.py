# BASE DE DATOS
coders = {
    1: {
        "id": 1048229292,
        "nombre": "Jander",
        "apellido": "Arguello",
        "edad": 30,
        "nvlIngles": "-A0"
    },
    2: {
        "id": 1048229296,
        "nombre": "Luisa",
        "apellido": "De la Rosa",
        "edad": 19,
        "nvlIngles": "C30"
    },
    3: {
        "id": 1048229297,
        "nombre": "Maria",
        "apellido": "Sanchez",
        "edad": 19,
        "nvlIngles": "C1"
    }
}

#create
def crear ():
    llave = max(coders) + 1
    nombre = (input("nombre: "))
    apellido = (input("apellido: "))
    edad = int(input("edad: "))
    id = int(input("id: "))
    ingles = input("nivel de ingles: ")

    coders[llave] = {
        "id": id,
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "nvlIngles": ingles
    }

    print("coder agregado")

#read
def leer ():
    print("\n lista de coders: ")
    for llave, coder in coders.items():
        print(f"{llave} -> {coder}")

#update
def actualizar ():
    id_buscar = int(input("id del coder a actulizar: "))
    
    for llave, coder in coders.items():
        if coder ["id"] == id_buscar:
            print("coder encontrado:", coder)
            coder["nombre"] = input("nuevo nombre: ")
            coder["apellido"] = input("nuevo apellido: ")
            coder["edad"] = input("nueva edad: ")
            coder["nvlIngles"] = input("nuevo nivel de ingles: ")
            print("actualizado")
            return
        print("no encontrado")

#dalete
def eliminar ():
    id_buscar = int(input("id del coder a eliminar: "))

    for llave, coder in coders.items():
        if coder ["id"] == id_buscar:
            coders.pop(llave)
            print("eliminado")
            return
        print("no encontrado")

#menu
opcion = ""

while opcion != "5":
    print("\n--- coder creado ---")
    print("1. crear")
    print("2. leer")
    print("3. actualizar")
    print("4. eliminar")
    print("5. salir")

    opcion =input("elige una opcion")
    if opcion == "1":
        crear()
    elif opcion == "2":
        leer()
    elif opcion == "3":
        actualizar()
    elif opcion == "4":
        eliminar()
    elif opcion == "5":
        print("saliendo")
    else:
        print("opcion invalida")