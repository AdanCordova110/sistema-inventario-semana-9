from producto import Producto

# Clase Inventario
class Inventario:
    def __init__(self):
        self.productos = []

    # Añadir producto
    def añadir_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("❌ Error: ID ya existe")
                return
        self.productos.append(producto)
        print("✅ Producto añadido")

    # Eliminar producto
    def eliminar_producto(self, id):
        for p in self.productos:
            if p.get_id() == id:
                self.productos.remove(p)
                print("✅ Producto eliminado")
                return
        print("❌ Producto no encontrado")

    # Actualizar producto
    def actualizar_producto(self, id, cantidad=None, precio=None):
        for p in self.productos:
            if p.get_id() == id:
                if cantidad is not None:
                    p.set_cantidad(cantidad)
                if precio is not None:
                    p.set_precio(precio)
                print("✅ Producto actualizado")
                return
        print("❌ Producto no encontrado")

    # Buscar por nombre
    def buscar_producto(self, nombre):
        encontrados = False
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                print(p.mostrar())
                encontrados = True
        if not encontrados:
            print("❌ No se encontraron productos")

    # Mostrar todos
    def mostrar_productos(self):
        if not self.productos:
            print("Inventario vacío")
        else:
            for p in self.productos:
                print(p.mostrar())
