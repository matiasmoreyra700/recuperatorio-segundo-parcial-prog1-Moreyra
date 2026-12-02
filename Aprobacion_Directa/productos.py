from validaciones import *
from archivos import*
import json
def buscar_producto(productos, codigo_buscado):
    retorno = None
    for codigo_existente in productos:
        if codigo_existente == codigo_buscado:
            retorno = codigo_existente


    return retorno


def registrar_producto(productos):
    
    print("\nRegistro de productos:\n")
    
    codigo = pedir_cadena("Codigo del producto: ")
    
    codigo_encontrado = buscar_producto(productos, codigo)
    
    if codigo_encontrado != None:
        print("ERROR El codigo ingresado ya esta en uso")
        return None
    
    nombre = pedir_cadena("Nombre del producto: ")
    categoria = pedir_cadena("Categoria del producto: ")
    while True:
        precio = pedir_entero("Precio del producto: ")
        if precio > 0:
            precio = float(precio)
            break
        else:
            print("Ingrese un valor mayor a 0")
            
    stock = pedir_entero("Stock del producto: ")
    stock_minimo = pedir_entero("Stock minimo del producto: ")
    nombre_proveedor = pedir_cadena("Nombre del proveedor: ")
    
    if stock == 0:
        estado = "Sin Stock"
    elif stock <= stock_minimo:
        estado = "Stock Minimo"
    else:
        estado = "Stock Normal"
        
    
    productos[codigo] ={
        "nombre" : nombre,
        "categoria" : categoria,
        "precio" : precio,
        "stock" : stock,
        "stock_minimo" : stock_minimo,
        "nombre_proveedor" : nombre_proveedor,
        "estado" : estado
        
    }
    
    print("Se registro el producto")
    
    return productos

def listar_productos(productos):

    print("Lista de productos:\n")
    
    for codigo in productos:
        
        articulo = productos[codigo]
        
        print("------------------")
        print("Codigo: ", codigo)
        print("Nombre: ", articulo["nombre"])
        print("Categoria: ", articulo["categoria"])
        print("Precio: ", articulo["precio"])
        print("Stock: ", articulo["stock"])
        print("Stock minimo: ", articulo["stock_minimo"])
        print("Proveedor: ", articulo["nombre_proveedor"])
        print("Estado: ", articulo["estado"])



def buscar_producto_codigo(productos):
    
    print("Buscar producto:")
    
    codigo = pedir_cadena("Codigo del producto: ")
    
    codigo_encontrado = buscar_producto(productos, codigo)
    
    if codigo_encontrado != None:
        
        articulo = productos[codigo_encontrado]
        
        print("Codigo encontrado\n")
        print("Nombre: ", articulo["nombre"])
        print("Categoria: ", articulo["categoria"])
        print("Precio: ", articulo["precio"])
        print("Stock: ", articulo["stock"])
        print("Stock minimo: ", articulo["stock_minimo"])
        print("Proveedor: ", articulo["nombre_proveedor"])
        print("Estado: ", articulo["estado"])
    else:
        print("No existe un producto con ese codigo")
        


def buscar_producto_categoria(productos):
    
    categoria = pedir_cadena("Categoria a buscar: ")
    contador = 0
    
    for articulo in productos:
        
        if categoria == productos[articulo]["categoria"]:
            print("\nCategoria encontrada:\n")
            print("Nombre: ", productos[articulo]["nombre"])
            print("Categoria: ", productos[articulo]["categoria"])
            print("Precio: ", productos[articulo]["precio"])
            print("Stock: ", productos[articulo]["stock"])
            print("Stock minimo: ", productos[articulo]["stock_minimo"])
            print("Proveedor: ", productos[articulo]["nombre_proveedor"])
            print("Estado: ", productos[articulo]["estado"])
            contador += 1
    if contador == 0:
        print("No se encontraron productos para esa categoria")
    
        
    





def modificar_producto(productos):
    
    codigo = pedir_cadena("Codigo del producto a modificar: ")
    
    codigo_encontrado = buscar_producto(productos, codigo)
    
    if codigo_encontrado != None:
        print(f"Modificando el producto con el codigo: {codigo}")
        nombre = pedir_cadena("Nombre del producto: ")
        categoria = pedir_cadena("Categoria del producto: ")
        while True:
            precio = pedir_entero("Precio del producto: ")
            if precio > 0:
                precio = float(precio)
                break
            else:
                print("Ingrese un valor mayor a 0")
            
        stock = pedir_entero("Stock del producto: ")
        stock_minimo = pedir_entero("Stock minimo del producto: ")
        nombre_proveedor = pedir_cadena("Nombre del proveedor: ")
    
        if stock == 0:
            estado = "Sin Stock"
        elif stock <= stock_minimo:
            estado = "Stock Minimo"
        else:
            estado = "Stock Normal"
        
    
        productos[codigo] ={
            "nombre" : nombre,
            "categoria" : categoria,
            "precio" : precio,
            "stock" : stock,
            "stock_minimo" : stock_minimo,
            "nombre_proveedor" : nombre_proveedor,
            "estado" : estado
        
        }
    else:
        print("El codigo ingresado no existe")
    return productos
    


def eliminar_producto(productos):
    
    codigo = pedir_cadena("Codigo del producto a eliminar: ")
    
    codigo_encontrado = buscar_producto(productos, codigo)
    
    if codigo_encontrado != None:
        confirmacion = input("Ingrese 'ELIMINAR' para confirmar: ")
        if confirmacion == "ELIMINAR":
            productos.pop(codigo)
        else:
            print("Eliminacion cancelada")
    
    
    return productos