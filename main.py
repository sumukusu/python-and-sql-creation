from BD.conexion import DAO
import VISTA.funciones
dao=DAO()

def menuPrincipal():
    while True:
        print("*** MENU PRINCIPAL ***")
        print("1. Listar personas")
        print("2. Agregar personas")
        print("3. Actualizar personas")
        print("4. Eliminar personas")
        print("5. Finalizar")
        opc=int(input("Ingrese una opción (1-5): "))
        if opc<1 or opc>5:
            print("Opción inválida")
        elif opc==5:
            print("Hasta la vista")
            dao.cerrarConexion()
            break
        else:
            ejecutarOpcionMenu(opc)

def ejecutarOpcionMenu(opc):
    if opc==1:
        try:
            personas=dao.listarPersonas()
            if len(personas) > 0:
                VISTA.funciones.listarPersonas(personas)
            else:
                print("La tabla no tiene personas")
        except:
            print("Error.... ")
    elif opc==2:
        persona=VISTA.funciones.leerDatosPersona()
        try:
            dao.crearPersona(persona)
        except:
            print("Error.... ")
    elif opc == 3:
        id = VISTA.funciones.leerIdPersona()
        persona=dao.buscarPersona(id)
        if  persona!= None:
            persona=VISTA.funciones.leerDatosNuevosPersona(persona)
            dao.actualizarPersona(persona)
        else:
            print("Persona no Existe")
    elif opc==4:
        id = VISTA.funciones.leerIdPersona()
        if dao.buscarPersona(id)!=None:
            dao.eliminarPersona(id)
        else:
            print("Persona no Existe")


menuPrincipal()

