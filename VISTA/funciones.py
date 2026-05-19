def listarPersonas(personas):
    print("\nNómina del personal\n")
    c=1
    for per in personas:
        datos="{0}. Id: {1} │ Rut: {2} │ Apellidos: {3} │ Nombres: {4} │ Genero: {5} │ Fono: {6}"
        print(datos.format(c,per[0],per[1],per[2],per[3],mostrarGenero(per[4]),per[5]))
        c+=1
    print("")

def mostrarGenero(genero):
    if genero==1:
        return "Femenino"
    else:
        return "Masculino"

def leerDatosPersona():
    # Falta validar datos >> TAREA
    rut=input("Rut: ")
    apellidos=input("Apellidos: ")
    nombres=input("Nombres: ")
    genero=int(input("Género: "))
    fono=int(input("Fono: "))
    persona=(0,rut,apellidos,nombres,genero,fono)
    return persona

def leerIdPersona():
    return int(input("Id persona a buscar: "))

def leerDatosNuevosPersona(persona):
    id=persona[0]
    rut = persona[1]
    apellidos = persona[2]
    nombres = persona[3]
    genero = persona[4]
    fono = persona[5]
    print(persona)
    while True:
        print("Id: ",id)
        print("1. Modifica Rut: ",rut)
        print("2. Modifica Apellidos: ",apellidos)
        print("3. Modifica Nombres: ",nombres)
        print("4. Modifica Género: ",genero)
        print("5. Modifica Fono: ",fono)
        print("6. Retornar")
        opc=int(input("Opción (1-6): "))
        if opc==1:
            rut=input("Nuevo Rut")
        elif opc==2:
            apellidos=input("Apellidos: ")
        elif opc==3:
            nombres=input("Nombres: ")
        elif opc==4:
            genero=int(input("Género: "))
        elif opc==5:
            fono=int(input("Apellidos: "))
        else:
            persona=(id,rut,apellidos,nombres,genero,fono)
            break
    return persona

