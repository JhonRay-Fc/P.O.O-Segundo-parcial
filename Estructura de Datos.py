import os


class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        """
        Constructor de la clase Producto.
        Se inicializan los atributos privados para encapsulamiento básico.
        """
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # Getters y Setters (Estilo Pythonico usando @property)
    # Permite acceder a producto.nombre en lugar de producto.get_nombre()
    # pero cumple con el requisito de tener métodos de acceso.
    @property
    def id(self):
        return self._id

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    @property
    def cantidad(self):
        return self._cantidad

    @cantidad.setter
    def cantidad(self, nueva_cantidad):
        self._cantidad = nueva_cantidad

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio):
        self._precio = nuevo_precio

    def __str__(self):
        """Metodo para representar el producto como texto (útil para imprimir)"""
        return f"ID: {self._id} | {self._nombre} | Cant: {self._cantidad} | ${self._precio:.2f}"


class Inventario:
    def __init__(self):
        self.productos = []  # Lista de productos (Requisito del ejercicio)

    def agregar_producto(self, producto):
        """Añade un producto si el ID no existe ya."""
        if self.buscar_por_id(producto.id):
            print(" Error: Ya existe un producto con ese ID.")
        else:
            self.productos.append(producto)
            print(" Producto agregado correctamente.")

    def eliminar_producto(self, id_producto):
        """Elimina un producto buscando por su ID."""
        producto = self.buscar_por_id(id_producto)
        if producto:
            self.productos.remove(producto)
            print(f" Producto con ID {id_producto} eliminado.")
        else:
            print(" Error: Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        """Actualiza cantidad o precio de un producto existente."""
        producto = self.buscar_por_id(id_producto)
        if producto:
            if nueva_cantidad is not None:
                producto.cantidad = nueva_cantidad
            if nuevo_precio is not None:
                producto.precio = nuevo_precio
            print(" Producto actualizado exitosamente.")
        else:
            print(" Error: Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        """Busca productos por nombre (insensible a mayúsculas/minúsculas)."""
        resultados = [p for p in self.productos if nombre.lower() in p.nombre.lower()]
        if resultados:
            print(f"\n Resultados encontrados para '{nombre}':")
            for p in resultados:
                print(p)
        else:
            print(" No se encontraron productos con ese nombre.")

    def buscar_por_id(self, id_producto):
        """Método auxiliar para encontrar un objeto producto por su ID."""
        for p in self.productos:
            if p.id == id_producto:
                return p
        return None

    def mostrar_inventario(self):
        """Muestra todos los productos en formato de tabla."""
        if not self.productos:
            print(" El inventario está vacío.")
        else:
            print("\n" + "=" * 50)
            print(f"{'ID':<5} | {'NOMBRE':<20} | {'CANT':<5} | {'PRECIO':<10}")
            print("-" * 50)
            for p in self.productos:
                print(f"{p.id:<5} | {p.nombre:<20} | {p.cantidad:<5} | ${p.precio:<10.2f}")
            print("=" * 50 + "\n")


def menu():
    inventario = Inventario()

    # Agregamos unos productos de prueba para no empezar vacíos
    inventario.agregar_producto(Producto("1", "Teclado Mecánico", 10, 45.00))
    inventario.agregar_producto(Producto("2", "Mouse Gamer", 15, 25.50))
    inventario.agregar_producto(Producto("3", "Laptop Dell", 5, 800.00))

    while True:
        print("\n--- SISTEMA DE GESTIÓN DE INVENTARIO ---")
        print("1. Agregar Producto")
        print("2. Eliminar Producto")
        print("3. Actualizar Producto")
        print("4. Buscar Producto por Nombre")
        print("5. Mostrar Todos los Productos")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_prod = input("Ingrese ID único: ")
            nombre = input("Ingrese nombre: ")
            try:
                cantidad = int(input("Ingrese cantidad: "))
                precio = float(input("Ingrese precio: "))
                nuevo_prod = Producto(id_prod, nombre, cantidad, precio)
                inventario.agregar_producto(nuevo_prod)
            except ValueError:
                print(" Error: La cantidad y el precio deben ser números.")

        elif opcion == "2":
            id_prod = input("Ingrese ID del producto a eliminar: ")
            inventario.eliminar_producto(id_prod)

        elif opcion == "3":
            id_prod = input("Ingrese ID del producto a actualizar: ")
            print("Deje en blanco si no desea modificar el campo.")
            cant_str = input("Nueva cantidad (Enter para omitir): ")
            precio_str = input("Nuevo precio (Enter para omitir): ")

            try:
                nueva_cant = int(cant_str) if cant_str else None
                nuevo_precio = float(precio_str) if precio_str else None
                inventario.actualizar_producto(id_prod, nueva_cant, nuevo_precio)
            except ValueError:
                print(" Error: Ingrese valores numéricos válidos.")

        elif opcion == "4":
            nombre = input("Ingrese nombre a buscar: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "5":
            inventario.mostrar_inventario()

        elif opcion == "6":
            print(" ¡Hasta luego!")
            break
        else:
            print(" Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu()