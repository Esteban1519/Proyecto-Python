"""Inventario de productos con una lista de diccionarios."""


def mostrar_titulo(func):
    """Decorador: escribe un título antes de ejecutar la función."""
    def wrapper(*args, **kwargs):
        print("\n--- Ejecutando:", func.__name__, "---")
        resultado = func(*args, **kwargs)
        return resultado
    return wrapper


def solo_texto(func):
    """Decorador: si se escribe un número donde va un texto, da error."""
    def wrapper(*args, **kwargs):
        texto = func(*args, **kwargs)
        if texto.isdigit():
            print("Error: aquí tiene que ser texto, no un número.")
            return None
        return texto
    return wrapper


@solo_texto
def pedir_nombre():
    """Pide el nombre por teclado."""
    return input("Nombre: ")


@mostrar_titulo
def insertar_elemento(datos):
    """Pide nombre y precio y añade el producto a la lista."""
    nombre = pedir_nombre()
    if nombre is None or nombre == "":
        print("Nombre no válido.")
        return
    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("Error: el precio tiene que ser un número.")
        return
    datos.append({"nombre": nombre, "precio": precio})
    print("Producto añadido.")


@mostrar_titulo
def buscar_elemento(datos):
    """Busca un producto por su nombre."""
    buscado = input("Nombre a buscar: ")
    for producto in datos:
        if producto["nombre"] == buscado:
            print("Encontrado:", producto["nombre"], "-", producto["precio"], "€")
            return
    print("No existe ese producto.")


@mostrar_titulo
def modificar_elemento(datos):
    """Cambia el precio de un producto (se elige por su número)."""
    try:
        numero = int(input("Número de producto: "))
        producto = datos[numero - 1]
        producto["precio"] = float(input("Nuevo precio: "))
        print("Precio modificado.")
    except ValueError:
        print("Error: tienes que escribir un número.")
    except IndexError:
        print("Error: no existe ese producto.")


@mostrar_titulo
def eliminar_elemento(datos):
    """Borra un producto de la lista (se elige por su número)."""
    try:
        numero = int(input("Número de producto: "))
        datos.pop(numero - 1)
        print("Producto eliminado.")
    except ValueError:
        print("Error: tienes que escribir un número.")
    except IndexError:
        print("Error: no existe ese producto.")


@mostrar_titulo
def mostrar_todos(datos):
    """Muestra todos los productos."""
    if len(datos) == 0:
        print("No hay productos.")
    for i in range(len(datos)):
        print(i + 1, "-", datos[i]["nombre"], "-", datos[i]["precio"], "€")


def main():
    """Menú que se repite hasta elegir salir."""
    datos = []
    while True:
        print("\n1. Añadir elemento")
        print("2. Buscar elemento")
        print("3. Modificar elemento")
        print("4. Eliminar elemento")
        print("5. Mostrar todos")
        print("6. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            insertar_elemento(datos)
        elif opcion == "2":
            buscar_elemento(datos)
        elif opcion == "3":
            modificar_elemento(datos)
        elif opcion == "4":
            eliminar_elemento(datos)
        elif opcion == "5":
            mostrar_todos(datos)
        elif opcion == "6":
            print("Adiós")
            break
        else:
            print("Opción no válida")


main()
