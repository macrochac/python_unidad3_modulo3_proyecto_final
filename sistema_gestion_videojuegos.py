facturas = {}

historial = []

videojuegos = {
    "VG001": {
        "nombre": "FIFA 26",
        "plataforma": "PLAYSTATION 5",
        "precio": 250000,
        "cantidad": 10,
        "ventas": 2
    },
    "VG002": {
        "nombre": "ZELDA: BREATH OF THE WILD",
        "plataforma": "NINTENDO SWITCH",
        "precio": 220000,
        "cantidad": 5,
        "ventas": 1
    },
    "VG003": {
        "nombre": "FORZA HORIZON 5",
        "plataforma": "XBOX ONE",
        "precio": 210000,
        "cantidad": 8,
        "ventas": 4
    },
    "VG004": {
        "nombre": "FABLE 3",
        "plataforma": "PLAYSTATION 5",
        "precio": 250000,
        "cantidad": 10,
        "ventas": 2
    }
}

# Menu principal se carga en una variable y luego se repite hasta que se digite la opcion 8
menu="""
----- TIENDA DE VIDEOJUEGOS -----

1. Agregar Videojuego
2. Mostrar Inventario
3. Buscar Videojuego
4. Actualizar Videojuego
5. Registrar Venta
6. Mostrar Estadísticas
7. Mostrar Historial
8. Eliminar Videojuego
9. Salir
"""
opcion = ""

# Permite agregar video juegos a la tienda.
def agregar_videojuego():
    codigo = input("Ingrese CODIGO del Video Juego: ").strip().upper()
    if codigo in videojuegos:
        print(f"Video Juego ya esta registrado: {videojuegos[codigo]["nombre"]}")
    else:
        nombre = input("Ingrese NOMBRE del Video Juego: ").strip().upper()
        plataforma = input("Ingrese PLATAFORMA del Video Juego: ").strip().upper()
        precio = float(input("Ingrese PRECIO del Video Juego: ").strip())
        cantidad = int(input("Ingrese CANTIDAD del Video Juego: ").strip())
        if precio >=0 and cantidad >=0 and nombre != "" and plataforma != "":
            videojuegos[codigo] = {
                "nombre":nombre,
                "plataforma":plataforma,
                "precio":precio,
                "cantidad":cantidad,
                "ventas": 0
            }
            print(f"\nVideo juego Creado, CODIGO:{codigo} NOMBRE:{nombre} PLATAFORMA:{plataforma}")
            historial.append(f"Video juego Creado, CODIGO:{codigo} NOMBRE:{nombre} PLATAFORMA:{plataforma}")
        else:
            print("Informacion invalidad por favor revise datos vacios iguales o menores a cero (0).")

# Nos visualiza el inventario actual de la tienda.
def mostrar_inventario():
    if len(videojuegos) == 0:
        print("No hay Video Juegos registrados.")
    else:
        print("\n---------- LISTADO GENERAL DE VIDEO JUEGOS ----------")
        for codigo in videojuegos:
            print(f"\nCodigo: {codigo}")
            print(f"Nombre: {videojuegos[codigo]["nombre"]}")
            print(f"Plataforma: {videojuegos[codigo]["plataforma"]}")
            print(f"Precio: {videojuegos[codigo]["precio"]}")
            print(f"Cantidad: {videojuegos[codigo]["cantidad"]}")
            print(f"Ventas: {videojuegos[codigo]["ventas"]}")
        historial.append("Se mostro el inventario actual.")

# Permite buscar un video en la tienda por dos opciones diferentes.
def buscar_videojuego():
    op = ""
    print("\n---- BUSCAR VIDEO JUEGO ----")
    print("1. Por Codigo.")
    print("2. Por Plataforma\n")
    op = input("Seleccione una opcion (1-2): ").strip()

    if op=="1":
        codigo = input("\nIngrese CODIGO del Video Juego a buscar: ").strip().upper()
        if codigo in videojuegos:
            print("\nCodigo:", codigo)
            print("Nombre:", videojuegos[codigo]["nombre"])
            print("Plataforma:", videojuegos[codigo]["plataforma"])
            print("Precio:", videojuegos[codigo]["precio"])
            print("Cantidad:", videojuegos[codigo]["cantidad"])
            print("Ventas:", videojuegos[codigo]["ventas"])
            historial.append(f"Se busco un video juego por CODIGO y se encontro {codigo}")
        else:
            print(f"\nVideo Juego con el CODIGO: {codigo} no esta registardo en la tienda")
            historial.append(f"Se busco un video juego por CODIGO y no se encontro: {codigo}")
    
    elif op =="2":
        encontrar = False
        plataforma = input("\nIngrese la PLATAFORMA del Video Juego a buscar: ").strip().upper()
        for codigo in videojuegos:
            if plataforma in videojuegos[codigo]["plataforma"]:
                print("\nCodigo:", codigo)
                print("Nombre:", videojuegos[codigo]["nombre"])
                print("Precio:", videojuegos[codigo]["precio"])
                print("Cantidad:", videojuegos[codigo]["cantidad"])
                print("Ventas:", videojuegos[codigo]["ventas"])
                encontrar = True
                historial.append(f"Se busco video juegos por PLATAFORMA y se encontro {plataforma}")
        if encontrar==False:
            print(f"\nla tienda no tiene ningun Video Juegos registrado con esta PLATAFORMA: {plataforma}")
            historial.append(f"Se busco video juegos por PLATAFORMA y no se encontro {plataforma}")
    else:
        print("Opcion no validad, regresando a menu principal.")
        print("\n")

# Actualiza lo que el usuario quiera de un videojuego.
def actualizar_precio():
    codigo = input("\nIngrese CODIGO del Video Juego a actualizar: ").strip().upper()
    if codigo in videojuegos:
        print(f"Video Juego: {videojuegos[codigo]["nombre"]}")
        op = ""
        print("\n---- QUE DESEA ACTUALIZAR ----")
        print("1. Nombre")
        print("2. Plataforma")
        print("3. Precio")
        print("4. Cantidad\n")
        op = input("Seleccione una opcion (1-4): ").strip()
        if op=="1":
            print("\n---- Actualizando Nombre ----")
            nombre = input("Ingrese NOMBRE del Video Juego: ").strip()
            if nombre!="":
                print(f"Se actualizo NOMBRE del juego: {videojuegos[codigo]["nombre"]} a {nombre} correctamente")
                historial.append(f"Se actualizo NOMBRE del juego: {videojuegos[codigo]["nombre"]} a {nombre}")
                videojuegos[codigo]["nombre"] = nombre
            else:
                print("NOMBRE esta vacio.")
        elif op =="2":
            print("\n---- Actualizando Plataforma ----")
            plataforma = input("Ingrese PLATAFORMA del Video Juego: ").strip()
            if plataforma!="":
                print(f"Se actualizo PLATAFORMA del juego: {videojuegos[codigo]["nombre"]} de {videojuegos[codigo]["plataforma"]} a {plataforma} correctamente")
                historial.append(f"Se actualizo PLATAFORMA del juego: {videojuegos[codigo]["nombre"]} de {videojuegos[codigo]["plataforma"]} a {plataforma}")
                videojuegos[codigo]["plataforma"] = plataforma
            else:
                print("Plataforma esta vacio.")
        elif op =="3":
            print("\n---- Actualizando Precio ----")
            precio = int(input("Ingrese el PRECIO del Video Juego: ").strip())
            if precio!=0:
                print(f"Se actualizo PRECIO del juego: {videojuegos[codigo]["nombre"]} de {videojuegos[codigo]["precio"]} a {precio} correctamente")
                historial.append(f"Se actualizo PRECIO del juego: {videojuegos[codigo]["nombre"]} de {videojuegos[codigo]["precio"]} a {precio}")
                videojuegos[codigo]["precio"] = precio
            else:
                print("El precio no puede ser igual a 0.")
        elif op =="4":
            print("\n---- Actualizando Cantidad ----")
            cantidad = int(input("Ingrese la CANTIDAD del Video Juego: ").strip())
            if cantidad!=0:
                print(f"Se actualizo la CANTIDAD del juego: {videojuegos[codigo]["nombre"]} de {videojuegos[codigo]["cantidad"]} a {cantidad} correctamente")
                historial.append(f"Se actualizo la CANTIDAD del juego: {videojuegos[codigo]["nombre"]} de {videojuegos[codigo]["cantidad"]} a {cantidad}")
                videojuegos[codigo]["cantidad"] = cantidad
            else:
                print("la cantidad no puede ser igual a 0.")
        else:
            print("Opcion no validad, regresando a menu principal.")
            print("\n")
    else: 
        print(f"Video Juego con el codigo: {codigo} no esta registardo en la tienda")

# Registra la venta de un videojuego en la tienda.
def registrar_venta():
    codigo = input("Ingrese CODIGO del Video Juego: ").strip().upper()
    if codigo in videojuegos:
        print(f"Video Juego: {videojuegos[codigo]["nombre"]}")
        cantidad = int(input("\nIngrese cantidad a vender: ").strip())
        if cantidad > 0:
            if cantidad <= videojuegos[codigo]["cantidad"]:
                total = cantidad * videojuegos[codigo]["precio"]
                dct = False
                if total >= 500000:
                    descuento = (total * 0.10)
                    total -= descuento
                    dct = True
                facturas = {
                    "juego":videojuegos[codigo]["nombre"],
                    "precio":videojuegos[codigo]["precio"],
                    "cantidad":cantidad,
                    "total":total
                }
                
                videojuegos[codigo]["cantidad"] -= cantidad
                videojuegos[codigo]["ventas"] += cantidad

                print("\n---- FACTURA DE VENTA -----")
                print(f"\nJuego: {facturas['juego']}")
                print(f"Precio Unitario: {facturas['precio']}")
                print(f"Cantidad Vendida: {facturas['cantidad']}")
                if dct==True: print(f"Ventas mayores a $500.000 tiene descuento de (10%): {descuento}")
                print(f"Total Factura: {facturas['total']}")
                print("\nVenta registrada correctamente")
                historial.append(f"Se realizo la venta del juego: {videojuegos[codigo]["nombre"]}")
            else:
                print(f"la cantidad: {cantidad} es mucho mayor de la del Stock")
        else:
            print(f"la cantidad: {cantidad} debe ser mayor a cero(0)")
    else:
         print(f"Video juego con el CODIGO: {codigo} no esta creado en la tienda")

# Muestra estadisticas detalladas de como esta la tienda.
def mostrar_estadisticas():
    suma=0
    video_costoso=0
    nombre_costoso=""
    video_cantidad=0
    nombre_cantidad=""
    vendido=0
    nombre_vendido=""
    print("\n---------- ESTADISTICAS DE LA TIENDA ----------")
    print(f"\nTotal de video juegos registrados: {len(videojuegos)}")
    for codigo in videojuegos:
        suma += videojuegos[codigo]["precio"]
        if video_costoso < videojuegos[codigo]["precio"]:
            video_costoso = videojuegos[codigo]["precio"]
            nombre_costoso = videojuegos[codigo]["nombre"]
        if video_cantidad < videojuegos[codigo]["cantidad"]:
            video_cantidad = videojuegos[codigo]["cantidad"]
            nombre_cantidad = videojuegos[codigo]["nombre"]
        if vendido < videojuegos[codigo]["ventas"]:
            vendido = videojuegos[codigo]["ventas"]
            nombre_vendido = videojuegos[codigo]["nombre"]
    print(f"Valor total del inventario: {suma}")
    print(f"Video Juego mas Costoso es: {nombre_costoso} con precio de: {video_costoso}")
    print(f"Video Juego con mas cantidad es: {nombre_cantidad} cantidad: {video_cantidad}")
    print(f"Video Juego con mas Ventas es: {nombre_vendido} con {vendido} Ventas")
    print(f"Promedio de los precios: {suma/len(videojuegos)}")
    historial.append("Se mostro las estadisticas de la tienda")
    
def mostrar_historial():
    print("\n---------- HISTORIAL MOVIMIENTOS DE LA TIENDA ----------\n")
    for detalles in historial:
        print(f"Detalle: {detalles}.")

# Permite eliminar video juegos.
def eliminar_videojuego():
    codigo = input("Ingrese CODIGO del Video Juego: ").strip().upper()
    if codigo in videojuegos:
        print(f"Se elimino el juego con el codigo: {videojuegos[codigo]}")
        historial.append(f"Se elimino el juego con el codigo: {videojuegos[codigo]}")
        del videojuegos[codigo]
    else: 
        print(f"Video Juego con el codigo: {codigo} no esta registardo en la tienda")

while True:
    print(menu)
    opcion= input("Seleccione una opcion (1-9): ").strip()
    if opcion=="1":
        agregar_videojuego()
    elif opcion=="2":
        mostrar_inventario()
    elif opcion=="3":
        buscar_videojuego()
    elif opcion=="4":
        actualizar_precio()
    elif opcion=="5":
        registrar_venta()
    elif opcion=="6":
        mostrar_estadisticas()
    elif opcion=="7":
        mostrar_historial()
    elif opcion=="8":
        eliminar_videojuego()
    elif opcion=="9":
        print("Saliendo del sistema...")
        break
    else:
       print("Opcion no validad.")
       print("\n")

