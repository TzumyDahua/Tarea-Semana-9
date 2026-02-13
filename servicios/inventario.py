from modelos.producto import Producto

class Inventario:
    def __init__(self):
        # Lista privada que almacena objetos de tipo Producto
        self.__productos = []

    def agregar_producto(self, producto):
        # Validar que el ID no se repita 
        if any(p.id == producto.id for p in self.__productos):
            print(f"Error: Ya existe un producto con está ID {producto.id}.")
            return False 
        self.__productos.append(producto)
        print("Producto agregado con éxito.")
        return False
    def eliminar_producto(self, id_producto):
        for p in self.__productos:
            if p.id == id.producto:
                self.__productos.remove(p)
                print(f"Producto con ID {id_producto} eliminado.")
                return False 
            print("Error producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for p in self.__productos:
            if p.id == id.producto:
                if nueva_cantidad is not None:
                    p.cantidad = nueva_cantidad
                    if nuevo_precio is not None:
                        p.precio = nuevo_precio
                        print("Producto actualiado con éxito.")
                        return False 
                    print("Error: Producto no encontrado.")
                    return False
                
    def buscar_por_nombre(self, nombre):
        # Condiciones parciales usando compresión de LIstas 
        resultados = [p for p in self.__productos if nombre.lower() in p.nombre.lower()]
        return resultados
    def mostrar_inventario(self):
        if not  self.__productos:
            print("El inventario está vacío.")
        else:
            print("\n--- Listado de Inventario ---")
            for p in self.__productos:
                print(p)      
                
                



            
