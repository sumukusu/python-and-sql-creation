import mysql.connector
from mysql.connector import Error

class DAO():    # acrónimo de Data Access Object
    def __init__(self):
        # conectandose con la BD MySQL
        try:
            self.conexion = mysql.connector.connect(
                host='localhost',   # hosting
                port=3306,          # puerto de conexión
                user='root',        # usuario de MySql
                password='root',    # contraseña de MySql
                db='poo'            # nombre de la BD
            )
        except Error as ex:
            print("Error de conexión: {0} ".format(ex))

    def listarPersonas(self):
        if self.conexion.is_connected():
            try:
                cursor=self.conexion.cursor()
                cursor.execute("SELECT *FROM persona ORDER BY apellidos ")
                resultado=cursor.fetchall()
                return resultado
            except Error as ex:
                print("Error de conexión: {0} ".format(ex))
        if (self.conexion.is_connected()):
            print("SI")
        else:
            print("NO")

    def crearPersona(self,persona):
        if self.conexion.is_connected():
            try:
                cursor=self.conexion.cursor()
                query="INSERT INTO persona (id,rut,apellidos,nombres,genero,fono) VALUES ({0},'{1}','{2}','{3}',{4},{5})"
                cursor.execute(query.format(0,persona[1],persona[2],persona[3],persona[4],persona[5]))
                self.conexion.commit()
                print("Persona agregada exitosamente")
            except Error as ex:
                print("Error de conexión: {0} ".format(ex))

    def eliminarPersona(self,idEliminar):
        if self.conexion.is_connected():
            try:
                cursor=self.conexion.cursor()
                query="DELETE FROM persona WHERE id = {0}"
                cursor.execute(query.format(idEliminar))
                self.conexion.commit()
                print("Persona eliminada exitosamente")
            except Error as ex:
                print("Error de conexión: {0} ".format(ex))

    def buscarPersona(self,id):
        if self.conexion.is_connected():
            try:
                cursor=self.conexion.cursor()
                cursor.execute("SELECT * FROM persona WHERE id = {0}".format(id))
                resultado=cursor.fetchone()
                return resultado
            except Error as ex:
                print("Error de conexión: {0} ".format(ex))

    def actualizarPersona(self,persona):
        if self.conexion.is_connected():
            try:
                cursor=self.conexion.cursor()
                query="UPDATE persona SET rut='{0}',apellidos='{1}',nombres='{2}',genero={3},fono={4} WHERE id={5}"
                cursor.execute(query.format(persona[1],persona[2],persona[3],persona[4],persona[5],persona[0]))
                self.conexion.commit()
                print("Persona actualizada correctamente")
            except Error as ex:
                print("Error de conexión: {0} ".format(ex))

    def cerrarConexion(self):
        if self.conexion.is_connected():
            self.conexion.close()
            print("Conexión cerrada exitosamente")
