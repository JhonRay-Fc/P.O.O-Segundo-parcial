import json  # guarda y carga datos continuamente
import os


class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"ID: {self.id} | {self.nombre} | Cant: {self.cantidad} | ${self.precio:.2f}"

    def to_dict(self):
        """Convierte el objeto a diccionario para guardarlo en JSON"""
        return {"id": self.id, "nombre": self.nombre, "cantidad": self.cantidad, "precio": self.precio}


class Inventario:
    def __init__(self):
        # Usamos un DICCIONARIO para búsqueda rápida por ID [cite: 335, 496]
        self.productos = {}
        self.archivo = "inventario.json"
        self.cargar_desde_archivo()

    def guardar_en_archivo(self):
        """Serializa y guarda la colección en un archivo JSON"""
        try:
            with open(self.archivo, 'w') as f:
                # Guardamos los objetos convertidos a diccionarios
                datos = {id_p: p.to_dict() for id_p, p in self.productos.items()}
                json.dump(datos, f, indent=4)
        except Exception as e:
            print(f"Error al guardar: {e}")

    def cargar_desde_archivo(self):
        """Carga los datos del archivo al iniciar el programa [cite: 318]"""
        if os.path.exists(self.archivo):
            try:
                with open(self.archivo, 'r') as f:
                    datos = json.load(f)
                    for id_p, d in datos.items():
                        self.productos[id_p] = Producto(d['id'], d['nombre'], d['cantidad'], d['precio'])
            except Exception as e:
                print(f"Error al cargar datos: {e}")

    def añadir_producto(self, producto):
        """Añade un producto usando su ID como clave única [cite: 384]"""
        if producto.id in self.productos:
            print(" El ID ya existe.")
        else:
            self.productos[producto.id] = producto
            self.guardar_en_archivo()
            print("Producto añadido.")

    def eliminar_producto(self, id_p):
        """Elimina un producto de la colección por su clave [cite: 413]"""
        if id_p in self.productos:
            del self.productos[id_p]
            self.guardar_en_archivo()
            print(f" Producto {id_p} eliminado.")
        else:
            print("No encontrado.")

    def actualizar_producto(self, id_p, cantidad=None, precio=None):
        if id_p in self.productos:
            if cantidad is not None: self.productos[id_p].cantidad = cantidad
            if precio is not None: self.productos[id_p].precio = precio
            self.guardar_en_archivo()
            print("Producto actualizado.")
        else:
            print("No encontrado.")

    def buscar_por_nombre(self, nombre):
        """Búsqueda flexible usando colecciones [cite: 475]"""
        encontrados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        if encontrados:
            for p in encontrados: print(p)
        else:
            print("No hay coincidencias.")

    def mostrar_todos(self):
        if not self.productos:
            print("Vacio.")
        else:
            for p in self.productos.values():
                print(p)


def menu():
    inv = Inventario()
    while True:
        print("\n--- INVENTARIO SEGUNDO PARCIAL ---")
        print("1. Añadir | 2. Eliminar | 3. Actualizar | 4. Buscar | 5. Ver Todo | 6. Salir")
        op = input("Opción: ")

        if op == "1":
            id_p = input("ID: ")
            nom = input("Nombre: ")
            can = int(input("Cant: "))
            pre = float(input("Precio: "))
            inv.añadir_producto(Producto(id_p, nom, can, pre))
        elif op == "2":
            inv.eliminar_producto(input("ID a borrar: "))
        elif op == "3":
            id_p = input("ID: ")
            can = input("Nueva Cant (Enter para omitir): ")
            pre = input("Nuevo Precio (Enter para omitir): ")
            inv.actualizar_producto(id_p, int(can) if can else None, float(pre) if pre else None)
        elif op == "4":
            inv.buscar_por_nombre(input("Nombre: "))
        elif op == "5":
            inv.mostrar_todos()
        elif op == "6":
            break


if __name__ == "__main__":
    menu()