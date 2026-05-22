import psycopg2

def conectar():
    return psycopg2.connect(
        host="localhost",
        database="tarea1",
        user="postgres",
        password="18402001J@se"
    )

def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alumno (
            id SERIAL PRIMARY KEY,
            carnet VARCHAR(15) UNIQUE NOT NULL,
            nombre VARCHAR(100) NOT NULL,
            apellido VARCHAR(100) NOT NULL,
            carrera VARCHAR(150),
            email VARCHAR(150),
            telefono VARCHAR(20),
            fecha_registro DATE DEFAULT CURRENT_DATE
        );
    """)

    conexion.commit()
    cursor.close()
    conexion.close()

def agregar_alumno():

    carnet = input("Carnet: ")
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    carrera = input("Carrera: ")
    email = input("Email: ")
    telefono = input("Telefono: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO alumno
        (carnet, nombre, apellido, carrera, email, telefono)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (carnet, nombre, apellido, carrera, email, telefono))

    conexion.commit()

    print("Alumno agregado correctamente.")

    cursor.close()
    conexion.close()

def listar_alumnos():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM alumno")

    alumnos = cursor.fetchall()

    print("\nLISTA DE ALUMNOS\n")

    for alumno in alumnos:
        print(alumno)

    cursor.close()
    conexion.close()

def modificar_alumno():

    carnet = input("Carnet del alumno a modificar: ")

    nombre = input("Nuevo nombre: ")
    apellido = input("Nuevo apellido: ")
    carrera = input("Nueva carrera: ")
    email = input("Nuevo email: ")
    telefono = input("Nuevo telefono: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE alumno
        SET nombre=%s,
            apellido=%s,
            carrera=%s,
            email=%s,
            telefono=%s
        WHERE carnet=%s
    """, (nombre, apellido, carrera, email, telefono, carnet))

    conexion.commit()

    print("Alumno actualizado.")

    cursor.close()
    conexion.close()

def eliminar_alumno():

    carnet = input("Carnet del alumno a eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM alumno
        WHERE carnet=%s
    """, (carnet,))

    conexion.commit()

    print("Alumno eliminado.")

    cursor.close()
    conexion.close()

def menu():

    crear_tabla()

    while True:

        print("\n--- MENU CRUD ---")
        print("1. Agregar alumno")
        print("2. Modificar alumno")
        print("3. Listar alumnos")
        print("4. Eliminar alumno")
        print("5. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar_alumno()

        elif opcion == "2":
            modificar_alumno()

        elif opcion == "3":
            listar_alumnos()

        elif opcion == "4":
            eliminar_alumno()

        elif opcion == "5":
            print("Programa finalizado.")
            break

        else:
            print("Opcion invalida.")

menu()