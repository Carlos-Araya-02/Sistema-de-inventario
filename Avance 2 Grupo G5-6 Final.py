# Programa creado por Carlos Araya, Luis Barboza, Marian Esquivel, Francisco Mata y Angie Salazar

inventario = {}

#menu de opciones principal
def menu():
    print("-------------------------------------")
    print("Bienvenidos al programa de inventario")
    print("-------------------------------------")
    print("\nMenú Principal:")
    print("1. Recepción de mercadería")
    print("2. Salida de mercadería")
    print("3. Inventario")
    print("4. Eliminar producto del inventario")
    print("5. Salir")
    print("")

# Definición de la clase Producto para representar cada artículo en el inventario
class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio


# Función para agregar un nuevo producto al inventario
def agregar_producto(inventario):
    nombre = input("Ingrese el nombre del producto: ")
    cantidad = int(input("Ingrese la cantidad inicial: "))
    precio = float(input("Ingrese el precio por unidad: "))
    producto_nuevo = Producto(nombre, cantidad, precio)
    inventario[nombre] = producto_nuevo
    print("Producto agregado con éxito.")

# Función para eliminar un producto del inventario
def eliminar_producto(inventario):
    nombre = input("Ingrese el nombre del producto que desea eliminar: ")
    if nombre in inventario:
        del inventario[nombre]
        print("Producto eliminado del inventario.")
    else:
        print("El producto no se encuentra en el inventario.")

# menu de almacenar mercaderia
def menualmacen():
    print("-------------------------------------")
    print("Bienvenidos al menu de almacenar")
    print("-------------------------------------")
    print("1. Nueva mercaderia")
    print("2. Devolucion de mercaderia")
    print("3. Atras")
    opcion = input("Ingrese su opción: ")
    if opcion.lower() == "1":
        print("Almacenar mercadería:")
        print("¿La mercadería está completa?")
        opcion = input("Ingrese su opción (Si/No): ")
        if opcion.lower() == "si":
            print("Registrar mercadería...")
            agregar_producto(inventario)
            # agregar un bucle para seguir agregando registros

        elif opcion.lower() == "no":
            print("Mercadería incompleta.")
            print("¿Desea registrarla incompleta? (Si/No)")
            opcion = input("Ingrese su opción: ")
            if opcion.lower() == "si":
                print("Resgistrar mercaderia incompleta")
                menu_registrar_incompleta()
            else:
                menu()
    elif opcion.lower() == "2":
        print("Devolución de mercadería:")
        print("¿La devolución está completa?")
        opcion = input("Ingrese su opción (Si/No): ")
        if opcion.lower() == "si":
            print("Registrar devolución completa")
            agregar_producto(inventario)
            # agrgar un bucle para decidir si seguir agregando registros

        elif opcion.lower() == "no":
            print("Devolución incompleta.")
            print("¿Desea registrarla incompleta? (Si/No)")
            opcion = input("Ingrese su opción: ")
            if opcion.lower() == "si":
                menu_registrar_incompleta()
            else:
                menu()
    elif opcion.lower() == "3":
        menu()
    else:
        print("")
        print("Opción no válida. Intente de nuevo.")
        menu()

#menu de salida de mercaderia
def menusalida():
    print("-------------------------------------")
    print("Bienvenidos al menu de salida")
    print("-------------------------------------")
    print("1. Venta de mercaderia")
    print("2. Cambio de mercaderia")
    print("3. Atras")
    opcion = input("Ingrese su opción: ")
    if opcion.lower() == "1":
        print("Nueva Venta")
        producto = input("Ingrese el producto que desea vender: ")
        cantidad = int(input("Ingrese la cantidad: "))
        print(f"Registrando venta de {cantidad} unidades de {producto} factura XXX...")
        #integrar direccion a la cual se va a integrar este registro

    elif opcion.lower() == "2":
        print("Nueva devolucion")
        factura= input("Ingrese el numero de factura: ")
        producto = input("Ingrese el producto a devolver: ")
        cantidad = int(input("Ingrese la cantidad: "))
        print(f"Devolucion de {cantidad} unidades de {producto} pertenecientes a la factura {factura}...")
        # integrar direccion a la cual se va a integrar este registro

    elif opcion.lower() == "3":
        menu()
    else:
        print("")
        print("Opción no válida. Intente de nuevo.")
        menu()


#mercaderia incompleta
def menu_registrar_incompleta():
    print("Menú de registrar mercadería incompleta")
    print("1. Registrar mercaderia incompleta")
    print("2. Devolucion de mercaderia incompleta")
    print("3. Atras")
    opcion = input("Ingrese su opción: ")
    if opcion.lower() == "1":
        print("Registrar mercadería incompleta...")
        agregar_producto(inventario)
        # agregar un bucle para seguir agregando registros

    elif opcion.lower() == "2":
        print("Devolución de mercadería incompleta:")
        print("Registrar devolución incompleta")
        agregar_producto(inventario)
        # agrgar un bucle para decidir si seguir agregando registros

    elif opcion.lower() == "3":
        menu()
    else:
        print("")
        print("Opción no válida. Intente de nuevo.")
        menu()

# Función para mostrar todos los productos en el inventario
def mostrar_inventario(inventario):
    print("Inventario:")
    for producto in inventario.values():
        print(f"Nombre: {producto.nombre}, Cantidad: {producto.cantidad}, Precio: {producto.precio}")

#funcion de consulta de mercaderia
def consulta_inventario():
    print("-------------------------------------")
    print("Bienvenidos al menu consultas")
    print("-------------------------------------")
    print("1. Consulta de articulos")
    print("2. Consulta de inventario")
    print("3. Atras")
    opcion = input("Ingrese su opción: ")
    if opcion.lower() == "1":
        print("Consulta de articulos")
        nombre = input("Ingrese el nombre de la mercadería: ")
        if nombre in inventario:
            print(f"De la referancia {nombre} hay XXX unidades.")
            #print(f"del producto {nombre} hay {inventario.cantidad}")
        else:
            print("El producto no se encuentra en el inventario.")

    elif opcion.lower() == "2":
        mostrar_inventario(inventario)

    elif opcion.lower() == "3":
        menu()
    else:
        print("")
        print("Opción no válida. Intente de nuevo.")

    # Función para consultar la cantidad de un artículo específico en el inventario
def consulta_articulos():

    print("-------------------------------------")
    print("Consulta de Artículos")
    print("-------------------------------------")
    nombre = input("Ingrese el nombre del artículo: ")
    if nombre in inventario:
        print(f"De la referencia {nombre} hay {inventario[nombre].cantidad} unidades.")
    else:
        print("El artículo no se encuentra en el inventario.")

#funcion de consulta de mercaderia
def consulta_inventario():
    print("-------------------------------------")
    print("Bienvenidos al menú de consultas")
    print("-------------------------------------")
    print("1. Consulta de artículos")
    print("2. Consulta de inventario")
    print("3. Atrás")
    opcion = input("Ingrese su opción: ")
    if opcion == "1":
        consulta_articulos()
    elif opcion == "2":
        mostrar_inventario(inventario)
    elif opcion == "3":
        menu()
    else:
        print("Opción no válida. Intente de nuevo.")

# Función para mostrar todos los productos en el inventario
def mostrar_inventario(inventario):
    print("Inventario:")
    for producto in inventario.values():
        print(f"Nombre: {producto.nombre}, Cantidad: {producto.cantidad}, Precio: {producto.precio}")

# Ejecutar el menú principal
while True:
    menu()
    opcion = input("Ingrese una opcion: ")
    if opcion == "1":
        menualmacen()
    elif opcion == "2":
        menusalida()
    elif opcion == "3":
        consulta_inventario()
    elif opcion == "4":
        eliminar_producto(inventario)
    elif opcion == "5":
        print("¡Hasta luego!")
        exit()
    else:
        print("Opción no válida. Intente de nuevo.")

# Ejecutar el menú principal
while True:
    menu()
    opcion = input("Ingrese una opcion: ")
    if opcion == "1":
        print("")
        menualmacen()
    elif opcion == "2":
        print("")
        menusalida()
    elif opcion == "3":
        print("")
        consulta_inventario()
    elif opcion == "4":
        eliminar_producto(inventario)
    elif opcion == "5":
        print("¡Hasta luego!")
        exit()
    else:
        print("")
        print("Opción no válida. Intente de nuevo.")
        menu()
