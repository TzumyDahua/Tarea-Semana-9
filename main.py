from modelos.producto import Producto
from servicios.inventario import Inventario 

def menu():
    mi_inventario = Inventario()

    while True:
       print("\n=== SISTEMA DE GESTIIÓN DE INVENTARIO ===")
       print("1.Añadir producto")
       print("2.Eliminar producto")
       print("3.Actualizar producto")
       print("4.Buscar producto")
       print("5.Lista de inventario")
       print("6.Salir")

       opcion = input("Selecione una opción: ")
       if opcion == "1":
            try:
               id_p = int(input("Ingresar ID único: "))
               nombre = input("Ingrese nombre: ")
               cantidad = int(input("Ingrese cantidad: "))
               precio = float(input("Ingrese precio: "))
               nuevo_p = Producto(id_p, nombre, cantidad, precio)
               mi_inventario.agregar_producto(nuevo_p)
            except ValueError:
                print("Error: Ingrese los valores númericos válidos para Id, cantidad y precio")

       elif opcion == "2":
            id_p = int(input("Ingrese ID del producto a eliminar: "))
            mi_inventario.eliminar_producto(id_p)

       elif opcion == "3":   
           id_p = int(input("Ingrese Id del producto a actualizar: "))
           print("Deje en blanco si no desea cambiar el valor.")
           cant_str = input("Nueva cantidad: ")
           prec_str = input("Nuevo precio: ")

           cant = int(cant_str) if  cant_str else None
           prec = float(prec_str) if prec_str else None
           mi_inventario.actualizar_producto(id.p, cant, prec)


       elif opcion == "4":
           nombre = input("Ingrese nombre (o parte del nombre)a buscar: ")
           resultados = mi_inventario.buscar_por_nombre(nombre)
           if resultados:
               for r in resultados: print(r)
               else:
                   print("No se encontraron coincidencias.")

       elif opcion == "5":
           mi_inventario.mostrar_inventario()

       elif opcion == "6":
           print("Salinendo del sistema...")
           break
       else:
           print("Opción no válida.")
    
if __name__ == "__main__":
    menu()         