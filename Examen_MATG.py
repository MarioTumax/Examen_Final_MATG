import mysql.connector

conexion = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123456789",
    database = "Restaurante_db"
    )

cursor = conexion.cursor()

while True: 
    print("/*/*/*/ Menu de opciones /*/*/*/")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menu")
    print("4. Salir")
    op = input("Ingrese la opcion deseada: ")

    if op == "1": 
        plato = input("🍽️ Ingrese el nombre del plato que desea agregar: ").strip()
        if plato: 
            mysql = "Insert Into Platos(plato) Values(%s)"
            values = (plato,)
            cursor.execute(mysql,values)
            conexion.commit()
            print(f"✅ El plato '{plato}' se a agregado correctamente \n")
        else: 
            print("❌ No se puede agregar platos vacios \n")

    elif op == "2": 
        plato = input("🍽️ Ingrese el nombre del plato que desea eliminar: ").strip()
        mysql = "Delete From Platos Where plato = (%s)"
        values = (plato,)
        cursor.execute(mysql,values)
        conexion.commit()

        if cursor.rowcount > 0: 
            print(f"El plato '{plato}' a sido eliminado\n")
        else: 
            print(f"El plato '{plato}' no existe\n")

    elif op == "3": 
        cursor.execute("Select id, plato From Platos")
        platos = cursor.fetchall() 

        if len(platos) == 0: 
            print("📄 El menu esta vacio \n")
        else: 
            print("/*/*/*/ Menu /*/*/*/")
            for plato in platos: 
                print(f"{plato[0]}. {plato[1]}")
            print()
    elif op == "4":
        print("Saliendo... ")
        break
    else: 
        print("Opcion no valida")

cursor.close()
conexion.close()