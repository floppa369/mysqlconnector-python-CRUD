import mysql.connector


conn = mysql.connector.connect(
                            host = "tuhost",
                            user = "tuuser",
                            password  = "tupassword",
                            database  = "tuagenda",
    )

cursor = conn.cursor()



def mostrar(cursor):
    query = "select id ,nombre , telefono  from contactos order by id ASC"
    cursor.execute(query)
    contacts = cursor.fetchall()
    for contacto in contacts:
        print(contacto)

def insertar(conn,cursor):
    nombre =  input("ingresa el nombre del contacto:")
    telefono = input("ingresa el telefono del contacto:")

    query = (f"INSERT INTO contactos (nombre,telefono) values(%s,%s)")
    cursor.execute(query,(nombre,telefono))
    conn.commit()
    print(f"contacto: {nombre} , {telefono} insertado..")
    

def actualizar(conn,cursor):
      id_contacto =  input("ingresa el id del contacto a actualizar:")
      nombre =  input("ingresa el nuevo nombre del contacto:")
      telefono = input("ingresa el nuevo telefono del contacto:")
      query = "UPDATE contactos set nombre = %s , telefono = %s where id =%s"
      cursor.execute(query,(nombre,telefono,id_contacto))
      conn.commit()
      print(f"contacto  {id_contacto}  actualizado :)")


def eliminar(conn,cursor):
      id_contacto =  input("ingresa el id del contacto a eliminar:")
      query = "Delete from contactos where id = %s"
      cursor.execute(query,(id_contacto,))
      conn.commit()
      print(f"contacto eliminado  :()")


def cerrarconexion(cursor,conn):
    cursor.close()
    conn.close()




print("ingrese los contactos aqui: \n")
insertar(conn,cursor)


print("contactos al insertar\n")
mostrar(cursor)


print("actualizar contactos")
actualizar(conn,cursor)

print("contactos al actualizar:\n")
mostrar(cursor)

print("eliminar contacto\n")
eliminar(conn,cursor)

print("contactos al eliminar:\n")
mostrar(cursor)
cerrarconexion(cursor,conn)