from productos import *
from archivos import * 
from estadisticas import *
import json

verdadero = True
menu = 0
while verdadero:
    if menu == 0:
        #Muestra el menu
        print(f"\nEliga una opcion:\n\n1. Registrar productos\n2. Listar productos\n3. Buscar producto\n4. Buscar producto por categoría\n5. Modificar producto\n6. Eliminar producto\n7. Estadísticas\n0. Salir")
        menu += 1
    #Elige una opcion
    opcion = input("\nIngrese una opcion: ")
    match opcion:
        case "1":
            
            productos = validar_archivo()
            
            guardar_productos(registrar_producto(cargar_productos()))
        case "2":
            
            listar_productos(cargar_productos())
        
        case "3":
            buscar_producto_codigo(cargar_productos())
            
        case "4":
            buscar_producto_categoria(cargar_productos())
        
        case "5":
            guardar_productos(modificar_producto(cargar_productos()))
            
        case "6":
            
            guardar_productos(eliminar_producto(cargar_productos()))
        case "7":
            mostrar_estadisticas(cargar_productos())
            
            
        case "0":
            #Sale del programa
            print("Saliendo...")
            break
        
        case _:
            #Mensaje en caso de error
            print("Ingrese una opcion adecuada")